import os
import json
import re
from dotenv import load_dotenv

# Load Simulator Constants
load_dotenv()

# --- 🧬 Sovereign Paths (The Simulator Registry) ---
MASTER_FILE = os.getenv("DOC_OUTPUT_FILE", "30K_REFINED_MASTER.jsonl")      # Raw generation output
INGEST_QUEUE_FILE = os.getenv("INGEST_QUEUE_FILE", "full_queue.jsonl")    # Purified RAG Inflow
RAG_CACHE_DIR = os.getenv("RAG_CACHE_DIR", "./cache")                     # Local RAG cache
SILO_DIR = os.getenv("SILO_DIR", "./silos")                               # Forensic District Silos

# Ensure foundations exist
os.makedirs(RAG_CACHE_DIR, exist_ok=True)
os.makedirs(SILO_DIR, exist_ok=True)

# --- SILO MAPPING (Group doc_types WHICH CAN BE TURNED INTO SQL TABLES) ---
SILOS = {
    "Invoice": open(os.path.join(SILO_DIR, "INVOICES_OUT.jsonl"), 'w'),
    "Supplier Invoice (Inbound)": open(os.path.join(SILO_DIR, "INVOICES_IN.jsonl"), 'w'),
    "Sales Order": open(os.path.join(SILO_DIR, "SALES_ORDERS.jsonl"), 'w'),
    "Purchase Order": open(os.path.join(SILO_DIR, "PURCHASE_ORDERS.jsonl"), 'w'),
    "Technical Maintenance Log": open(os.path.join(SILO_DIR, "MAINTENANCE_LOGS.jsonl"), 'w'),
    "Collection Notice": open(os.path.join(SILO_DIR, "COLLECTION_NOTICES.jsonl"), 'w')
}

def process_master_to_silos():
    # 🧬 Sovereign Extraction (Phase 4)
    with open(MASTER_FILE, 'r') as f, open(INGEST_QUEUE_FILE, 'w') as out_f:
        print(f"🧹 [Cleanse] Commencing Final 30K Inflow Transformation...")
        processed_count = 0
        
        for line in f:
            try:
                data = json.loads(line)
            except:
                continue
            
            # --- 1. HARVEST RAW CONTENT (Sovereign Fuzzy Harvester) ---
            refined_data = data.get("refined_content", {})
            body_text = refined_data.get("file") or refined_data.get("text") or ""
            raw_meta = refined_data.get("metadata") or {}
            
            # --- 2. HARVEST NARRATIVE PROMPT DETAILS ---
            request_parts = data.get("request", {}).get("contents", [{}])[0].get("parts", [{}])
            request_text = request_parts[0].get("text", "") if request_parts else ""
            
            # 🧬 Sequential Flow Lock: High-fidelity district signature
            doc_type = "General"
            if "FOCUS: BAU: " in request_text:
                doc_type = request_text.split("FOCUS: BAU: ")[1].split("\n")[0].split(" | ")[0].strip()
            elif "FOCUS: SEQUENTIAL FLOW: " in request_text:
                doc_type = request_text.split("FOCUS: SEQUENTIAL FLOW: ")[1].split(" for ")[0].split("\n")[0].strip()
            elif "FOCUS: DEBTOR ESCALATION: " in request_text:
                doc_type = "Collection Notice"
            elif "FOCUS: PROJECT: " in request_text:
                doc_type = "Project Document"
            
            # Extract Author
            author_match = re.search(r"AUTHOR: (.*?) \((.*?)\)", request_text)
            author_name = author_match.group(1) if author_match else "Unknown Agent"
            author_title = author_match.group(2) if author_match else "Sovereign AI"
            
            # Normalize Quarter and Residency
            q_raw = str(raw_meta.get("quarter", "2022-Q1"))
            year_val = q_raw.split('-')[0]
            is_current = int(year_val) >= 2024 if year_val.isdigit() else False

            # 🧬 SQL-Readiness Lock: Preserve all original structured fields
            full_metadata = {
                "doc_id": raw_meta.get("id"),
                "filename": f"{raw_meta.get('id')}_{q_raw}.txt",
                "user_id": raw_meta.get("user_id"),
                "security-level": int(raw_meta.get("security_level") or raw_meta.get("security-level") or 30),
                "interest-group": raw_meta.get("interest_group") or raw_meta.get("interest-group") or ["Public"],
                "residency-mode": "current" if is_current else "archive",
                "doc_type": doc_type,
                "doc_purpose": doc_type,
                "year_of_pub": year_val,
                "processing_data": {
                    **raw_meta, # 🏛️ Forensic Preservation
                    "author_signature": f"{author_name}",
                    "author_title": author_title,
                    "quarter": q_raw
                }
            }

            coathanger_input = {
                "text": body_text,
                "metadata": full_metadata
            }
            
            # --- 3. MATERIALIZATION ---
            # Write to Inflow Queue
            out_f.write(json.dumps(coathanger_input) + "\n")
            
            # Route to audit silos
            if doc_type in SILOS:
                SILOS[doc_type].write(json.dumps(data) + "\n")
            
            processed_count += 1
            if processed_count % 5000 == 0:
                print(f"📊 Processed {processed_count}/{os.getenv('TOTAL_DOCS', '30000')} records...")

    # Close all specialized Silo files
    for silo_handle in SILOS.values(): 
        silo_handle.close()

    print(f"✅ Final Transformation Complete at {INGEST_QUEUE_FILE}")

if __name__ == "__main__":
    process_master_to_silos()