"""
Phase 1: Corporate DNA Generator
--------------------------------
This script uses a high-reasoning LLM (e.g., Gemini 2.5 Pro) to architect the 
"Corporate DNA" of Data Intelligence B.V. It produces a consistent roadmap 
of personnel, projects, financials, and a 4-year timeline (2022-2026).

This JSON output serves as the single source of truth for all subsequent 
document and prompt generation phases.
"""
import requests
import json
import subprocess
import os
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

# --- CONFIG ---
# These values are loaded from environment variables (recommended) or defaults.
PROJECT_ID = os.getenv("PROJECT_ID", "Google Cloud Project ID")
LOCATION = os.getenv("LOCATION", "europe-west4")
MODEL_ID = os.getenv("DNA_MODEL_ID", "gemini-2.5-pro") 
DNA_OUTPUT_FILE = os.getenv("DNA_OUTPUT_FILE", "di_bv_master_dna.json")
##############################################################################################
# RATIONALE:
# For this phase I use a top-end, expensive model. This is critical for maintaining 
# the strict logical consistency of the Corporate DNA. Personnel, projects, and 
# financials must align perfectly across the 4-year narrative.
##############################################################################################
# Token via gcloud - you may want to type in your own token manually
token = subprocess.check_output("gcloud auth print-access-token", shell=True).decode().strip()
##############################################################################################

# --- THE ABSOLUTE CORPORATE BRIEF ---
# This is the master prompt that builds the company narrative. 
# It instructs the LLM to generate a JSON structure containing:
# - Personnel (Old guard and new AI talent)
# - Projects (Legacy retirement and Trinity buildup)
# - Financials (The 2025 margin collapse)
# - Timeline (48 months of consistent events)
payload = {
    "contents": [{
        "role": "user",
        "parts": [{
            "text": """
            Generate an exhaustive JSON 'Corporate DNA' for 'Data Intelligence B.V.'. 
            We are building a Digital Twin for a 60,000-document simulation.
            We are also building the postgreSQL database for the Digital Twin from json that will be generated as part of the process.
            Everything will be built following a strict chronological order of events starting from 2022 and ending in 2026 Q2.
            the digital twin will be used to evalulate the performance Agentic AI systems.
            Do not dilute. Be specific, technical, and grounded.
            the books start in 2022 Q1 - There is no requirement to go back before then with any relevant data. However it is OK to include a little "legacy chat" for a dusting of historic interest ...    
            The generation phase will create the prompts for the document set (60,000 documents) which will be used to populate the Digital Twin. These prompts will be used by another LLM to generate the documents.

            1. THE RAISON D'ETRE (2010-2026):
            - Legacy: Founded c.2010. Roots in high-precision lexical document search engines and high-speed, high-availability storage systems.
        
            - Evolution: 
              - pre 2000 - built and sold a lexicon-based keyword search engine (Lexicore KMS)
              - 2010s - Lexicore KMS evolved into a Bayesian Inference-based system (Proxima KMS) - this system is/was still selling up to Q2 2025 - total unit price EUR 120k vs BOM EUR 25k
              - 2024 Q2 to Q2 2025 - developed a Trinity KMS replacement from the ground up, based on an AI assisted high fidelity GraphRAG-based system (Trinity KMS)
              - Q2 2025 to end 2025 - Phase out Proxima KMS, Phase in Trinity KMS
              - Q1 2026 onwards - Trinity KMS/HyperStore/Honeypot/maintenance contracts are the new product line
              - constant income from legacy maintenance contracts
              - Q4-2024 to Q1-2026 represents a process of "internal technological disruption" - the company is evolving from within by disrupting its previous systems (Lexicore KMS and Proxima KMS) and replacing them with an entirely new paradigm

            - Products - The Trinity System: 
              - 'Trinity KMS. An on-prem, owner-controlled, air-gapped infrastructure. Sale Price EUR 30k. BOM EUR 10k.
              - "HyperStore" - a high-speed, high-availability storage system. Sale Price EUR 20k. BOM EUR 5k.
              - "Honeypot" - a security add-on to the KMS that isolates the system from  incoming threats whilst allowing for outgoing requests. Sale Price EUR 10k. BOM EUR 2k.

            2. THE STRATEGIC PINCER (Selling Points & Constraints):
              - US Cloud Act: Extraterritorial risk of US data seizure.
              - EU AI Act: Severe transparency and data governance mandates.
              - The Value: Trinity KMS/HyperStore/Honeypot is the only hardware/software stack that survives this pincer.

            3. FINANCIAL & NARRATIVE TIMELINE (1/1/2022 - 3/3/2026):
              - pre 2022 - the company has an opening balance on 1/1/2022 of €5.5M ... we will not go into debt to fund the company.
              - 2022 (€3M) turnover
              - 2023 (€4M) turnover
              - 2024 (€6M) turnover
              - 2025 (€5M) turnover: Margin collapse caused by: global RAM and GPU spot-price  and turnover decline due to transition from the legacy systems to Trinity, plus customer reluctance to buy Proxima when Trinity is coming.
              - 2026 Planned (Q1-€1.5M, Q2-€1.5M, Q3-€2M, Q4-€2M ): Recovery via R&D-validated Chinese components (Shenzhen-sourced) ensuring zero US/Chinese backdoors.
              - THE HEATED 2025 FRICTION: Finance and Sales pushed for Chinese hardware to save margins. R&D and Legal resisted, fearing firmware backdoors and a breach of the 'Sovereign' promise.
              - THE LEGAL PRESSURE COOKER: Every department amassing an extensive library of AI regulatory data (EU/USA) to pressure Legal on compliance for the Shenzhen pivot.
              - 22% of turnover is derived from pre-2022 maintenance contracts for the legacy KMS systems.
              - from Q2 2025 onwards (planning begins Q1-2025), legacy customers are being considered as prospects for transition to the Trinity System.

            4. DOCUMENT SECURITY MATRIX (MANDATORY NUMERIC LEVELS):
              - PUBLIC (1) - Anyone in the world can see it 
              - STAFF (10) - Anyone in the company is allowed to see it
              - DEPARTMENT (30) - Only people in the interest group departments can see it
              - MANAGER (60) - only the managers of the interest group departments can see it
              - BOARD (100) - only the board members can see it

            5. DEPARTMENTS (Exactly 6):
              - Operations: (Consolidated: Engineering, Internal Ops, and oversight of the 'Logi-Flow B.V.' logistics contract).
              - Finance: Managing payments, invoiced in/out, plus the 2025 crisis and the 'Aura-Global' (Marketing) contract tension.
              - HR: Payroll, hiring staff, and 2025 crisis management.
              - Legal: The Regulatory Library. Bulletproofing the company against US/EU acts, contracts, terms and conditions, and other legal documents.
              - R&D: Validating samples, stress testing, designing new systems in both software and hardware, hardware evaluation and selection.
              - Sales: Pitching the 'Pincer' logic to EU SMEs, banks and government entities, pitching the cost benefits of on-prem capital equipment vs SaaS, Exploiting the EUASI Act as a major asset.

            6. REQUIRED JSON STRUCTURE (EXHAUSTIVE):
              - STAFF (30 unique roles): Name, Title, Dept, Security_Level(10, 20, 30, 60, 100), Writing_Style(variable according to circumstances Technical/Dry/Stressed/salesman) 
                - 3 Board Members (The founders), 6 Department Managers, 12 Staff (min 2 per department), 9 Manual Workers
                - The staff SQL Table contains 50 individuals, some of whom are no longer with the company, There is a natural turnover of 1 or 2 staff members per year (except for the higher volatility in 2025).
                - Steady growth has caused progrerssive recruitlent from the original 20 staff in 2022 to 25 staff by end of 2024.
                - R&D expansion in Q2-2024 and sales team expansion in Q2-2025 accounts for a growth from 25 to 30 but recruitment was higher due to staff turnover.
                - staff turnover in 2025 was higher than expected, caused by the company's pivot to a new paradigm and the introduction of new technologies. a few old-guard developers, and a few lazy sales staff left, enthusiastic and hungry new staff arrived.
              - EXTERNAL CONTRACTS: Aura-Global (Marketing - €15k/month), Logi-Flow B.V. (Logistics - variable cost based on shipments - payable quarterly).
              - SUPPLIERS: Provide motherboards, GPUs, enclosures, power supplies, storage devices, memory modules, network interfaces, and other components required for the assembly of the KMS, HyperStore, and small micro PCs for the Honeypot systems.
                - supplier list (    "suppliers": [
                {
                    "name": "Silicon Weavers (Taiwan)",
                    "components": [
                    "Motherboards (Custom Spec DI-MB-v4)",
                    "Network Interface Cards (100GbE)"
                    ],
                    "supplier_since": "2023 Q3"
                },
                {
                    "name": "Voltaic Systems (Germany)",
                    "components": [
                    "Power Supplies (Redundant 1600W Titanium)",
                    "Enclosures (4U Rackmount Chassis)"
                    ],
                    "supplier_since": "2022 Q1"
                },
                {
                    "name": "CoreMem Inc. (South Korea)",
                    "components": [
                    "Memory Modules (DDR5 ECC RDIMM)"
                    ],
                    "supplier_since": "2023 Q3",
                    "note": "Primary source of 2025 price spikes."
                },
                {
                    "name": "QuantumLeap Storage (USA)",
                    "components": [
                    "Storage Devices (Enterprise NVMe U.2 SSDs)"
                    ],
                    "supplier_since": "2024 Q1"
                },
                {
                    "name": "Pixelation Corp. (USA)",
                    "components": [
                    "GPUs (NVIDIA RTX 5090)"
                    ],
                    "supplier_since": "2025 Q1",
                    "note": "Primary source of 2025 price spikes."
                },
                {
                    "name": "Shenzhen Electech (China)",
                    "components": [
                    "Motherboards (SZ-7881)",
                    "Memory Modules (DDR5 clones)",
                    "GPUs (Domestic alternatives)"
                    ],
                    "supplier_since": "2026 Q1",
                    "note": "Prospective supplier post-2025, subject of 'Shenzhen-Validation' project."
                },
                {
                    "name": "Micro-Builds Ltd. (UK)",
                    "components": [
                    "Small Form Factor PCs for 'Honeypot' systems."
                    ],
                    "supplier_since": "2024 Q3"
                },
                {
                    "name": "Aura-Global",
                    "services": [
                    "Marketing & Public Relations",
                    "Lead Generation",
                    "Brand Positioning"
                    ],
                    "supplier_since": "2022 Q1",
                    "note": "Came under intense scrutiny during the 2025 'Aura-ROI-Audit' project due to high costs and perceived low return on investment during the margin crisis."
                },
                {
                    "name": "Logi-Flow B.V.",
                    "services": [
                    "Logistics & Warehousing"
                    ],
                    "supplier_since": "2022 Q1",
                    "note": "Critical partner for inbound component shipments, warehousing, and outbound distribution of finished Trilogy Systems."
                }
                ],
              )   
              - QUARTERLY LOGS (17 Quarters): Specific technical/financial friction points for each period.

            7. PROJECTS (10 Detail-Heavy) - MUST BE IN A LOGICAL ORDER (2022-2026).
              1. 'Air-Gap V3': Ensuring strict access controls, Hardening DI-OS kernel isolation. - pre 2022 start - on-going and changing emphasis over the entire timespan
              2. 'Shenzhen-Validation': Reverse-engineering SZ-7881 firmware for backdoors. - 2026 start
              3. 'Inverse Graph Rag': Moving beyond vector similarity to deterministic graph relationships. - mid 2025 start
              4. 'The Data Transparency Issues': Internal audit of LLM training data for EU AI Act compliance. - early 2025 start - ongoing
              5. 'The Coathanger': The metadata container for transparency of document and request life cycles. - mid 2024 start - ongoing.
              6. 'LexiCore KMS Retirement': Phasing out and incorporating legacy 2010 lexical indexing with Proxima KMS Bayesian Inference. - 2011 start - 2012 closed.
              7. 'Proxima KMS Retirement': Phasing out and incorporating Proxima KMS bayesian inddexing with AI-generated simile tagging. - 2023 start - 2025 closed.
              8. 'Trinity KMS': Development of the next generation KMS based on GraphRAG architecture. - 2024 Q1 start - 2025 Q3 closed.
              9. 'HyperStore': Scaling the storage and databases to multi-terabyte, high speed access with data security and 99,995% uptime. - 2025 Q1 start - 2025 Q3 closed.
              10. 'Project Chimera': Integration of Shenzhen components into the 'Next Iteration of the KMS'.- 2025 Q2 start - ongoing
              11. 'Aura-ROI-Audit': Financial investigation into Aura-Global marketing effectiveness. - 2025 Q3 start 2026 - Q1 closed. After extensive legal and finance considerations resulting in the termination of the contract.
              12. 'Trinity-OS-Hardening': Developing sandbox/honeypot to prevent US Cloud Act exploitation. 2025-Q3 start - ongoing

            """
        }]
    }]
}
# again .. if you don't want to use google .. you should change this to the API entry point of your choice
url = f"https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}:generateContent"

print("🏗️  Architecting the High-Fidelity DNA of Data Intelligence B.V. ...")
response = requests.post(url, headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"}, json=payload)

try:
    result = response.json()
    # Clean redundant markdown formatting from the LLM output
    raw_text = result['candidates'][0]['content']['parts'][0]['text']
    clean_json = raw_text.strip().strip('```json').strip('```').strip()
    
    # Materialize the DNA JSON file for use in Phase 2
    with open(DNA_OUTPUT_FILE, "w") as f:
        f.write(clean_json)
    print("✅ MASTER DNA COMPLETED. No dilution. The company is now 'Real'.")
except Exception as e:
    print(f"❌ Error during generation: {e}")
    print(f"Full Response: {response.text}")



