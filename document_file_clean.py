import os
import json
import re
from dotenv import load_dotenv

# Load Simulator Constants
load_dotenv()

# --- 🧬 Sovereign Paths (The Simulator Registry) ---
MASTER_FILE = os.getenv("DOC_OUTPUT_FILE", "60K_REFINED_MASTER.jsonl")      # Raw generation output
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
    "Collection Notice": open(os.path.join(SILO_DIR, "COLLECTION_NOTICES.jsonl"), 'w'),
    "Delivery Note": open(os.path.join(SILO_DIR, "DELIVERY_NOTES.jsonl"), 'w'),
    "Logistics Component Receipt": open(os.path.join(SILO_DIR, "LOGISTICS_RECEIPTS.jsonl"), 'w')
}
# Maintenance Contract Invoices share the outbound invoices silo (same file handle, no double-open)
SILOS["Maintenance Contract Invoice"] = SILOS["Invoice"]
# Contract Partner Invoices route to inbound invoices silo (same as supplier invoices)
SILOS["Contract Partner Invoice (Inbound)"] = SILOS["Supplier Invoice (Inbound)"]

def process_master_to_silos():
    # 🧬 Sovereign Extraction (Phase 4)
    with open(MASTER_FILE, 'r') as f, open(INGEST_QUEUE_FILE, 'w') as out_f:
        print(f"🧹 [Cleanse] Commencing Final 30K Inflow Transformation...")
        processed_count = 0
        
        for line in f:
            try:
                data = json.loads(line)
            except json.JSONDecodeError as e:
                print(f"⚠️ Skipping malformed JSON line: {e}")
                continue
            
            # --- 1. HARVEST RAW CONTENT (Sovereign Fuzzy Harvester) ---
            # NOTE: Gemini models may return varying JSON structures. This code is designed
            # to be resilient to common variations in LLM output formatting.
            # See: /home/company_sim/Documentation/Gemini_Output_Resilience.md for full details.
            
            refined_data = data.get("refined_content", {})
            
            # GEMINI RESILIENCE: The generated document content may be keyed as 'file', 'text',
            # 'content', 'body', or 'document' depending on the model's interpretation.
            # We check multiple common variants to maximize compatibility.
            body_text = (
                refined_data.get("file") or
                refined_data.get("text") or
                refined_data.get("content") or  # Common Gemini alternative
                refined_data.get("body") or      # Another possible variant
                refined_data.get("document") or  # Rare but seen in early outputs
                refined_data.get("bill_of_materials") or  # BOM doc variant
                ""
            )
            # Ensure body_text is always a string
            if not isinstance(body_text, str):
                body_text = json.dumps(body_text) if body_text else ""
            
            # GEMINI RESILIENCE: Metadata may be nested under 'metadata' key or returned
            # as a flat structure at the top level of refined_content. We attempt both.
            raw_meta = refined_data.get("metadata") or {}
            if not raw_meta and isinstance(refined_data, dict):
                # If no explicit metadata block, extract likely metadata fields from root
                possible_meta_keys = ["id", "quarter", "security_level", "security-level", 
                                      "interest_group", "interest-group", "user_id", "year"]
                raw_meta = {k: refined_data[k] for k in possible_meta_keys if k in refined_data}
            
            # --- 2. HARVEST NARRATIVE PROMPT DETAILS ---
            contents = data.get("request", {}).get("contents", [])
            if not contents:
                print("⚠️ Skipping document with no request contents")
                continue
            request_parts = contents[0].get("parts", [{}])
            if not request_parts:
                print("⚠️ Skipping document with no request parts")
                continue
            request_text = request_parts[0].get("text", "")
            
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
            is_sequential = "FOCUS: SEQUENTIAL FLOW: " in request_text
            entity_id = raw_meta.get("id", "UNKNOWN")  # e.g. C_0043, SUP_002 — the sim entity ref
            SEQ_PREFIX_MAP = {
                "Invoice": "INV", "Maintenance Contract Invoice": "MCI",
                "Supplier Invoice (Inbound)": "SIN", "Contract Partner Invoice (Inbound)": "CON",
                "Sales Order": "SAL", "Purchase Order": "POR",
                "Delivery Note": "DEL", "Logistics Component Receipt": "REC",
                "Collection Notice": "COL", "Project Document": "PRJ",
            }
            if is_sequential:
                # Extract the pre-baked SEQ_ ref number from the document body (includes chain counter)
                # e.g. SEQ_INV_C_0043_0004 — globally unique, no suffix needed
                seq_id_match = re.search(r'\bSEQ_[A-Z]{2,4}_\S+', body_text)
                if seq_id_match:
                    doc_ref = seq_id_match.group(0).rstrip('*').rstrip()
                else:
                    # Fallback: construct from doc_type prefix + entity_id
                    # Occurs only if LLM failed to preserve the pre-assigned reference number in the body
                    # advancing_docs fix in generate_document_prompts.py prevents this in future runs
                    prefix = SEQ_PREFIX_MAP.get(doc_type, "SEQ")
                    doc_ref = f"SEQ_{prefix}_{entity_id}"
            else:
                doc_ref = entity_id  # BAU: nemo_inflow_control appends _{abs_idx} for uniqueness
            full_metadata = {
                "id": entity_id,        # Entity ref — used by nemo_inflow_control as fallback name seed
                "filename": f"{doc_ref}_{q_raw}.txt",  # SEQ_ name drives coathanger bypass detection
                "user_id": raw_meta.get("user_id"),
                "security-level": int(raw_meta.get("security_level") or raw_meta.get("security-level") or 30),
                "interest-group": raw_meta.get("interest_group") or raw_meta.get("interest-group") or ["Public"],
                "residency-mode": "current" if is_current else "archive",
                "doc_type": doc_type,
                "doc_purpose": "Transaction" if is_sequential else doc_type,
                "intent": "Financial Record" if is_sequential else "",
                "year_of_pub": year_val,
                "processing_data": {
                    **raw_meta, # 🏛️ Forensic Preservation
                    "author_signature": f"{author_name}",
                    "author_title": author_title,
                    "quarter": q_raw,
                    "is_sequential": is_sequential,
                    "other_party": raw_meta.get("customer_name", "")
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
                print(f"📊 Processed {processed_count}/{os.getenv('TOTAL_DOCS', '60000')} records...")

    # Close all specialized Silo files
    for silo_handle in SILOS.values(): 
        silo_handle.close()

    print(f"✅ Final Transformation Complete at {INGEST_QUEUE_FILE}")

if __name__ == "__main__":
    process_master_to_silos()