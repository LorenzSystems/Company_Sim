"""
Phase 3: Asynchronous Document Generator (The Refinery)
-------------------------------------------------------
The final stage of the pipeline. This script consumes the 'Prompt Atlas' 
(Phase 2) and uses a high-speed, cost-effective LLM (e.g., Gemini 2.0 Flash) 
to generate the full body text for all 60,000 documents.

Features:
- Asynchronous batching for high throughput.
- Error handling and side-file logging for 'ghost' (malformed) characters.
- Maintains metadata integrity for RAG/Agentic evaluation.
"""
import json, asyncio, time, random, os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

# --- 1. CONFIGURATION --- 
INPUT_FILE = os.getenv("DOC_PROMPT_FILE", "./60K_document_prompts.jsonl")
OUTPUT_FILE = os.getenv("DOC_OUTPUT_FILE", "./60K_REFINED_MASTER.jsonl")
GHOST_FILE = os.getenv("GHOST_MASTER_FILE", "./REFINERY_GHOSTS.jsonl") 

PROJECT_ID = os.getenv("PROJECT_ID", "Google Cloud Project ID")
LOCATION = os.getenv("LOCATION", "europe-west4")
MODEL_ID = os.getenv("DOCUMENT_MODEL_ID", "gemini-2.5-flash-lite") 

client = genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION)

def get_processed_count():
    count = 0
    if os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, 'r') as f:
            count += sum(1 for _ in f)
    if os.path.exists(GHOST_FILE):
        with open(GHOST_FILE, 'r') as f:
            count += sum(1 for _ in f)
    return count

async def process_one(semaphore, line, i):
    """Refines a single document prompt using the Vertex AI API."""
    async with semaphore:
        data = json.loads(line)
        data['line_index'] = i 
        for attempt in range(3): # Internal retry for transients
            try:
                prompt_text = data['request']['contents'][0]['parts'][0]['text']
                response = await client.aio.models.generate_content(
                    model=MODEL_ID,
                    contents=prompt_text,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                        max_output_tokens=8192,
                        response_mime_type="application/json"
                    )
                )
                
                if response and response.text:
                    # Clean potential markdown backticks before parsing
                    raw_text = response.text.replace("```json", "").replace("```", "").strip()
                    # strict=False allows control characters (newlines/tabs) inside the JSON string
                    data['refined_content'] = json.loads(raw_text, strict=False)
                    return data, "SUCCESS"

            except Exception as e:
                # Handle rate limiting (429) and server-side transients (500)
                if "429" in str(e) or "500" in str(e):
                    await asyncio.sleep(2 ** attempt + random.uniform(0, 1))
                    continue
                # If it's a structural/JSON error after AI response, flag for Ghost File
                data['refinery_error'] = str(e)
                return data, "GHOST"
                
        return data, "GHOST"

async def main():
    # Check current progress to allow resume
    skip_to = get_processed_count()
    if skip_to > 0:
        print(f"♻️ Resuming from line {skip_to}...")
    
    semaphore = asyncio.Semaphore(10) 
    display_target = int(os.getenv("TOTAL_DOCS", "60000"))
    print(f"🚀 Launching the 'Full Monty' {display_target} Marathon at {LOCATION}...")
    
    start_time = time.time()
    count = 0
    ghost_count = 0

    # Count total lines efficiently (for progress total)
    total = sum(1 for _ in open(INPUT_FILE, 'r'))

    # Open both Master and Ghost files in append mode
    with open(OUTPUT_FILE, 'a') as f_out, open(GHOST_FILE, 'a') as f_err, open(INPUT_FILE, 'r') as f_in:
        # Move pointer to resume point
        for _ in range(skip_to): next(f_in, None)

        # Process in manageable chunks to keep event loop responsive
        CHUNK_SIZE = 100
        while True:
            # Check if we've hit the TOTAL_DOCS limit
            if (count + ghost_count + skip_to) >= display_target:
                print(f"\n🎯 TARGET REACHED: {display_target} documents processed. Stopping.")
                break
            
            chunk = []
            for _ in range(CHUNK_SIZE):
                # Check limit before reading each line
                if (count + ghost_count + skip_to) >= display_target:
                    break
                line = f_in.readline()
                if not line: break
                chunk.append(line)
            
            if not chunk: break

            # Create tasks for this specific chunk
            tasks = [process_one(semaphore, line, i + skip_to + count + ghost_count) for i, line in enumerate(chunk)]
            
            # Use as_completed to process quickly as they finish
            for task in asyncio.as_completed(tasks):
                result, status = await task
                if status == "SUCCESS":
                    f_out.write(json.dumps(result) + "\n")
                    count += 1
                else:
                    f_err.write(json.dumps(result) + "\n")
                    ghost_count += 1
                
                display_count = count + skip_to
                if display_count % 500 == 0:
                    elapsed = time.time() - start_time
                    rate = (count / elapsed) * 60 if elapsed > 0 else 0
                    print(f"📊 Progress: {display_count}/{total} | Rate: {rate:.1f} dpm | Ghosts: {ghost_count}")

        print(f"\n🏁 DONE. Master: {count} | Ghosts: {ghost_count}")
        print(f"⏱️ Total Time: {((time.time()-start_time)/3600):.2f} hours.")

if __name__ == "__main__":
    asyncio.run(main())