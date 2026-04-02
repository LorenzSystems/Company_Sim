import json, os
from dotenv import load_dotenv

load_dotenv()
# --- CONFIGURATION ---
GHOST_FILE = os.getenv("GHOST_MASTER_FILE", "REFINERY_GHOSTS.jsonl")
MASTER_INPUT = os.getenv("DOC_PROMPT_FILE", "60K_document_prompts.jsonl")
RECOVERY_FILE = os.getenv("GHOST_OUTPUT_FILE", "GHOST_RECOVERY_DOCS.jsonl")

def harvest():
    if not os.path.exists(GHOST_FILE):
        print(f"❌ Ghost file {GHOST_FILE} not found!")
        return

    # 1. Collect all failed line indices from the Ghost file
    ghost_indices = set()
    with open(GHOST_FILE, 'r') as f:
        for line in f:
            try:
                data = json.loads(line)
                if 'line_index' in data:
                    ghost_indices.add(data['line_index'])
            except json.JSONDecodeError:
                continue
    
    print(f"👻 Found {len(ghost_indices)} unique Ghost indices to recover.")

    # 2. Extract those exact lines from the original 60K input file
    recovered_count = 0
    with open(MASTER_INPUT, 'r') as f_in, open(RECOVERY_FILE, 'w') as f_out:
        for i, line in enumerate(f_in):
            if i in ghost_indices:
                f_out.write(line)
                recovered_count += 1
            
            # Progress update for large scan
            if i % 10000 == 0:
                print(f"🔍 Scanned {i}/{os.getenv('TOTAL_DOCS', '60000')} lines...")

    print(f"\n🏁 DONE. Recovered {recovered_count} prompts into {RECOVERY_FILE}.")
    print(f"🚀 To finish the marathon, point your main script to this recovery file!")

if __name__ == "__main__":
    harvest()
