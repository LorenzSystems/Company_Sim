"""
Phase 2: Document Prompt Orchestrator
-------------------------------------
A pure-Python deterministic engine that transforms the 'Corporate DNA' 
into a 60,000-document Prompt Atlas. 

This script handles the narrative "physics":
- Distribution of document types (Invoices, Memos, Logs, etc.)
- Temporal consistency (signing dates, maintenance cycles)
- Narrative triggers (the 2025 margin crisis, the Trinity pivot)
- Entity materialization for SQL/RAG evaluation.
"""
import json
import random
import os
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

# --- 1. CORE VARIABLES ---
# === 🧬 Sovereign Project Constants (April 2nd) ===
TOTAL_DOCS = int(os.getenv("TOTAL_DOCS", 60000))
OUTPUT_FILE = os.getenv("DOC_PROMPT_FILE", "30K_document_prompts.jsonl")
DNA_INPUT_FILE = os.getenv("DNA_INPUT_FILE", "di_bv_master_dna.json")
ENTITY_STATE_FILE = os.getenv("DOC_ENTITY_FILE", "sim_entities_state.json")

TIME_SLICES = [f"{y} Q{q}" for y in range(2022, 2026) for q in range(1, 5)] + ["2026 Q1", "2026 Q2"]

# --- SME NAME ENGINE ---
prefixes = [
    "Aero", "Alpha", "Apex", "Aqua", "Asset", "Aura", "Bio", "Calyx", "Cap", "Cere", 
    "Chron", "Coda", "Cyber", "Data", "Delta", "Dyna", "Eco", "Equi", "Euro", "Exo", 
    "Ferro", "Fid", "Flux", "Geo", "Heli", "Hexa", "Hydro", "Hyper", "Icon", "Infra", 
    "Iono", "Kinet", "Lexi", "Litho", "Lux", "Mech", "Medi", "Merc", "Meta", "Nano", 
    "Neuro", "Nord", "Omni", "Opti", "Ortho", "Pax", "Petro", "Pheno", "Phono", "Plat", 
    "Priv", "Pro", "Quant", "Quark", "Rhomb", "Scan", "Silex", "Socio", "Solv", "Spect", 
    "Syn", "Terra", "Titan", "Trans", "Urb", "Val", "Vantage", "Vect", "Veloc", "Veri", 
    "Vesta", "Volta", "Xenon", "Zenith", "Zetta"
]

cores = [
    "Base", "Beam", "Bit", "Bond", "Bridge", "Cast", "Cell", "Chord", "Core", "Craft", 
    "Edge", "Flow", "Forge", "Frame", "Fuse", "Gate", "Gear", "Gene", "Glint", "Graph", 
    "Grid", "Head", "Hedge", "Hive", "Host", "Hub", "Key", "Lab", "Lens", "Life", 
    "Line", "Link", "Logic", "Loom", "Mach", "Mark", "Matrix", "Mesh", "Mind", "Mode", 
    "Node", "Path", "Point", "Port", "Power", "Prism", "Pulse", "Ray", "Root", "Scale", 
    "Scope", "Script", "Seed", "Sense", "Shift", "Signal", "Site", "Solut", "Space", "Spark", 
    "Sphere", "Stack", "Step", "Stream", "Sync", "Sys", "Tech", "Tone", "Trace", "Track", 
    "Trend", "Trust", "Unit", "Vault", "Verse", "Vest", "View", "Vital", "Volt", "Wave", 
    "Way", "Wire", "Work", "Yield", "Zone"
]

suffixes = ["B.V.", "GmbH", "Co. Ltd", "S.A.S.", "S.r.l.", "S.L.", "S.A.", "PLC"]

suffix_to_country = {
    "B.V.": "NL", "GmbH": "DE", "Co. Ltd": "UK", "PLC": "UK",
    "S.A.S.": "FR", "S.A.": "FR", "S.r.l.": "IT", "S.L.": "ES",
    "Taiwan": "TW", 
    "Germany": "DE", 
    "China": "CN", 
    "South Korea": "KR", 
    "USA": "US",
    "UK": "UK"
}

SME_INDUSTRIES = [
    "Precision_Engineering", "Cold_Chain_Logistics", "Boutique_Legal_Audit", 
    "Urban_Infrastructure", "Renewable_Grid_Management", "Regional_Agri_Tech", 
    "Specialized_Pharma_Wholesale", "Sustainable_Textile_Manufacturing", 
    "High_Frequency_Trading_SME", "Naval_Architects", "Micro_Grid_Operators", 
    "Automated_Warehousing", "Cyber_Insurance_Boutique", "Waste_to_Energy_Plant", 
    "Aerospace_Component_Testing", "Satellite_Data_Broker", "Bespoke_Fintech_NL", 
    "Industrial_IoT_Security", "Carbon_Capture_Audit", "E_Commerce_Fulfillment", 
    "Medical_Imaging_Software", "Subsea_Robotics", "Green_Hydrogen_Consultancy", 
    "Strategic_Metals_Trading", "Local_Government_Digital_Office", 
    "Cloud_Native_Telecom_SME", "Forensic_Accountancy", "Circular_Economy_Ops", 
    "Semiconductor_Validation_SME", "Biometric_Access_Solutions"
]

def get_time_score(label):
    """
    Normalizes a quarter label (e.g., '2022 Q1') into a sortable integer.
    Used to ensure chronological integrity during prompt generation.
    """
    parts = label.split()
    return int(parts[0]) * 10 + int(parts[1][1])

def generate_name():
    return f"{random.choice(prefixes)}{random.choice(cores)} {random.choice(suffixes)}"

def normalize_to_q(date_str):
    """
    Converts ISO date strings (YYYY-MM-DD) from the DNA into the 'YYYY_QX' format
    used by the internal narrative engine.
    """
    # If it's already a Q-label (like "2022_Q1"), return as is
    if 'Q' in date_str.upper():
        return date_str
    
    # Handle ISO dates (YYYY-MM-DD)
    parts = date_str.replace('-', ' ').split()
    year = parts[0]
    month = int(parts[1])
    
    # Map month to quarter
    q_num = (month - 1) // 3 + 1
    return f"{year}_Q{q_num}"

# --- 3. CUSTOMER GENERATION (The 1,000 Legacy) ---
CUSTOMERS = []

for i in range(1, 1001):
    c_id = f"C_{i:04d}"
    name = generate_name()
    
    # Chronological Distribution
    if i <= 300:
        cohort = "DEEP_ARCHIVE"
        signup = random.choice(TIME_SLICES[:4]) # 2022
    elif i <= 900:
        cohort = "PROXIMA_PEAK"
        signup = random.choice(TIME_SLICES[4:13]) # 2023 to Q1 2025
    else:
        cohort = "TRINITY_NATIVE"
        signup = random.choice(TIME_SLICES[14:]) # Post Q2 2025

    # 2025 Sentiment Physics
    sentiment = "STALLING" if cohort == "DEEP_ARCHIVE" else "ANXIOUS"
    if cohort == "TRINITY_NATIVE": sentiment = "EAGER"

    CUSTOMERS.append({
        "id": c_id,
        "name": name,
        "cohort": cohort,
        "signup_date": signup,
        "maint_start_date": f"{int(signup[:4])+1} {signup[5:]}", # 12-Month Lag
        "sentiment_2025": sentiment,
        # Profile: Determine risk profile based on sentiment
        # (High 'STALLING' sentiment in 2025 drives the crisis data)
        "profile": "RISK" if sentiment == "STALLING" else "RELIABLE",
        "is_active": True
    })

# --- 4. PROSPECT GENERATION (The 250 'Hungry' Leads - SME FOCUS) ---
PROSPECTS = []

for i in range(1, 251):
    p_id = f"P_{i:04d}"  
    name = generate_name()
    industry = random.choice(SME_INDUSTRIES)
    segment = "SME" 
    
    # These are mostly Q2 2025 onwards (The Sales Expansion) - PRESERVED
    created_q = random.choice(TIME_SLICES[13:]) 

    # 2025 Reluctance: High probability of 'STALL' status - PRESERVED
    # This is the "Gravity" for your 2025 Crisis Narrative
    outcome = "STALLED" if "2025" in created_q and random.random() < 0.70 else "OPEN"
    
    # Lead Value Logic - PRESERVED
    # (High value for Proxima / Lower for Trinity-era leads)
    lead_value = 55000 if get_time_score(created_q) >= 20252 else 120000
    
    PROSPECTS.append({
        "id": p_id,
        "name": name,
        "industry": industry,     
        "segment": segment,       
        "created_quarter": created_q,
        "assigned_staff_id": random.randint(21, 30), # Maps to 'Hungry' staff in SQL
        "status": outcome,         # Standardized naming for SQL
        "lead_value": lead_value,
        "profile": "RISK" if outcome == "STALLED" else "RELIABLE",
        "country_code": suffix_to_country.get(name.split()[-1], "EU")
    })

# --- 5. EXPORT FOR SQL/DNA SYNC ---
customer_dna = {
    "active_customers": CUSTOMERS,
    "sales_pipeline": PROSPECTS
}

print(f"✅ Generated {len(CUSTOMERS)} Customers and {len(PROSPECTS)} Prospects.")

with open(DNA_INPUT_FILE, "r") as f:
    dna_data = json.load(f)

core = dna_data.get('corporate_dna', dna_data.get('corporateDNA', {}))
staff = core.get('staff', [])
projects = core.get('projects', [])
logs = core.get('quarterly_logs', [])
num_quarters = len(logs)
dna_suppliers = core['suppliers'] # <--- This is the birth of the list

SUPPLIERS = []
for i, s_info in enumerate(dna_suppliers):
    s_id = f"SUP_{i+1:03d}" # Deterministic ID generation
    is_risky_index = i in [2, 4, 5, 7] 
    profile = "RISK" if is_risky_index else "RELIABLE"
    
    name_from_dna = s_info['name']
    # Clean up suffix for country hinting
    if "(" in name_from_dna:
        actual_suf = name_from_dna.split('(')[-1].split(')')[0] 
    else:
        actual_suf = name_from_dna.split()[-1]
    SUPPLIERS.append({
        "id": s_id,
        "name": name_from_dna,
        "profile": profile,
        "suffix": actual_suf,
        "supplier_since": normalize_to_q(s_info.get('supplier_since', '2022 Q1')),
        "note": s_info.get('note', "")
    })
# Matrixing the External Contracts (Aura-Global, Logi-Flow)
dna_contracts = core.get('external_contracts', [])
CONTRACTS = []
for i, c_info in enumerate(dna_contracts):
    c_id = f"CON_{i+1:03d}"
    CONTRACTS.append({
        "id": c_id,
        "name": c_info['contractor_name'],
        "service": c_info.get('service', 'General Services'),
        "status": c_info.get('status', 'Active'),
        "start_date": c_info.get('start_date', '2022-01-01'),
        "end_date": c_info.get('end_date')
    })
 
# --- 5. MATERIALIZE ENTITIES FOR SQL HARVESTING ---
simulation_state = {
    "generated_at": "2026-03-31", # Today's Forensic Cycle
    "customers": CUSTOMERS,
    "prospects": PROSPECTS,
    "suppliers": SUPPLIERS,
    "contracts": CONTRACTS 
}

with open(ENTITY_STATE_FILE, "w") as f:
    json.dump(simulation_state, f, indent=4)

print("💾 Entities materialized to 'sim_entities_state.json'. Ready for SQL conversion.")

# --- 3. BAU FUNCTIONAL MAP ---
BAU_MAP = [
    {"type": "Invoice", "producing": "Finance", "min_sec": 30, "interest": ["Finance", "Operations"], "target": "CUSTOMER", "is_long": False},
    {"type": "Sales Order", "producing": "Operations", "min_sec": 30, "interest": ["Finance", "Operations", "Sales"], "target": "CUSTOMER", "is_long": False},
    {"type": "Delivery Note", "producing": "Operations", "min_sec": 30, "interest": ["Operations", "Sales"], "target": "CUSTOMER", "is_long": False},
    {"type": "Technical Maintenance Log", "producing": "Operations", "min_sec": 30, "interest": ["Operations", "R&D"], "target": "CUSTOMER", "is_long": False},
    {"type": "Contract / T&C Draft", "producing": "Legal", "min_sec": 60, "interest": ["Legal", "Finance", "Sales"], "target": "CUSTOMER", "is_long": True},
    {"type": "Supplier Invoice (Inbound)", "producing": "Finance", "min_sec": 30, "interest": ["Finance", "Operations"], "target": "SUPPLIER", "is_long": False},
    {"type": "Purchase Order", "producing": "Finance", "min_sec": 30, "interest": ["Finance", "Operations"], "target": "SUPPLIER", "is_long": False},
    {"type": "Logistics Component Receipt", "producing": "Operations", "min_sec": 30, "interest": ["Operations", "Finance"], "target": "SUPPLIER", "is_long": False},
    {"type": "Bill of Materials (BOM)", "producing": "Operations", "min_sec": 30, "interest": ["Operations", "Finance", "R&D"], "target": "INTERNAL", "is_long": False},
    {"type": "Sales Commission Payment", "producing": "Finance", "min_sec": 60, "interest": ["Finance", "Sales", "HR"], "target": "INTERNAL", "is_long": False},
    {"type": "Board Strategy / Performance Review", "producing": "Board", "min_sec": 100, "interest": ["Board"], "target": "INTERNAL", "is_long": True},
    {"type": "Marketing Performance Review", "producing": "Sales", "min_sec": 30, "interest": ["Sales", "Finance"], "target": "CONTRACT", "is_long": False},
    {"type": "Logistics Audit / SLA Check", "producing": "Operations", "min_sec": 30, "interest": ["Operations", "Finance"], "target": "CONTRACT", "is_long": False},
    {"type": "Contract Termination Notice / Legal Review", "producing": "Legal", "min_sec": 60, "interest": ["Legal", "Board", "Finance"], "target": "CONTRACT", "is_long": True}
]

# --- PROJECT:STRESS POINT TUPLES ---
PROJECT_STRESS_MAP = {
    "LexiCore KMS Retirement": "Legacy platform decommissioning friction / customer migration stress.",
    "Proxima KMS Retirement": "End-of-Life margin pressure / future pivot uncertainty.",
    "The Coathanger": "EU AI Act transparency requirements / auditability anxiety.",
    "Trinity KMS Development": "Intense engineering pressure to hit v1.0-RC1 release window.",
    "Inverse Graph Rag": "Theoretical R&D pressure to solve the V-RAG hallucination rift.",
    "The Data Transparency Issues": "Legal uncertainty regarding LLM training data provenance.",
    "HyperStore Development": "Technical performance anxiety / 99.995% uptime reliability stress.",
    "Project Chimera": "Controversial margin-recovery / Shenzhen supply chain trust crisis.",
    "Aura-ROI-Audit": "Forensic investigative pressure / contract termination risk.",
    "Trinity-OS-Hardening": "Security hardening against external exploitation / US Cloud Act risk.",
    "Shenzhen-Validation": "CRITICAL: Firmware reverse-engineering / searching for hidden backdoors.",
    "Staff Handbook Development": "Procedural standardization and company culture alignment."
}
ENTITY_STATE = {} # Tracks {id: {"last_type": "...", "quarter": "..."}}

# Forward-leaning Flows
# Update FLOWS
FLOWS = {
    "CUSTOMER": ["Sales Order", "Delivery Note", "Invoice", "Technical Maintenance Log"],
    "SUPPLIER": ["Purchase Order", "Logistics Component Receipt", "Supplier Invoice (Inbound)"],
    "CONTRACT": ["Marketing Performance Review", "Logistics Audit / SLA Check"]
}

# Unit Prices for Projections
PRICES = {
    "PROXIMA": 120000,
    "TRINITY": 80000 # Combined KMS + Hyper + Honey
}

print(f"🏗️  Generating {TOTAL_DOCS} work orders...")

# --- HELPER FOR TEMPORAL COMPARISON ---
def get_time_score(label):
    # Standardize: convert ISO dates "2023-07-01" to "2023_Q3" first
    clean_label = normalize_to_q(label).replace('-', ' ').replace('_', ' ')
    parts = clean_label.split() 
    
    # Extract the year and quarter
    y_part = [p for p in parts if len(p) == 4 and p.isdigit()][0]
    q_part = [p for p in parts if 'Q' in p.upper()][0]
    
    q_num = q_part.upper().replace('Q', '')
    return int(y_part) * 10 + int(q_num)

# --- 5. SEQUENTIAL ENGINE: CORE LOGIC ---

def get_target_units(q_log):
    # The log is now passed directly, no need for core['timeline']
    turnover = q_log.get('financial_summary', {}).get('turnover_approx_eur', 0)
    year = int(q_log['quarter'].split('-')[0]) # Note the hyphen swap
    price = PRICES["PROXIMA"] if year < 2025 else PRICES["TRINITY"]
    return max(1, turnover // price)

# Pre-calculate targets for all quarters
TARGETS = {q_log['quarter']: get_target_units(q_log) for q_log in logs}

with open(OUTPUT_FILE, "w") as f:
    num_quarters = len(logs)
    docs_per_quarter = TOTAL_DOCS // num_quarters
    
    for q_idx, q_log in enumerate(logs):
        q_label = q_log['quarter']
        current_q_score = get_time_score(q_label)
        year = current_q_score // 10
        
        # Quarter-specific pool of entities who signed up by now
        active_customers = [c for c in CUSTOMERS if current_q_score >= get_time_score(c['signup_date'])]
        active_suppliers = [s for s in SUPPLIERS if current_q_score >= get_time_score(s.get('supplier_since', '2022 Q1'))]
        
        # 1. PROCUREMENT: Order ahead for NEXT quarter's sales (if not last quarter)
        procurement_docs = []
        if q_idx + 1 < num_quarters:
            next_q_label = logs[q_idx+1]['quarter']
            units_needed = TARGETS[next_q_label]
            for _ in range(units_needed):
                for s in active_suppliers:
                    procurement_docs.append({"id": s['id'], "name": s['name'], "type": "Purchase Order", "role": "SUPPLIER"})

        # 2. SALES: New sales for THIS quarter
        sales_docs = []
        this_q_units = TARGETS[q_label]
        for _ in range(this_q_units):
            if active_customers:
                c = random.choice(active_customers)
                sales_docs.append({"id": c['id'], "name": c['name'], "type": "Sales Order", "role": "CUSTOMER"})

        # 3. ADVANCE FLOWS: Advance existing chains
        advancing_docs = []
        for entity_id, state in list(ENTITY_STATE.items()):
            role = "SUPPLIER" if entity_id.startswith("SUP_") else "CUSTOMER"
            flow = FLOWS[role]
            try:
                current_idx = flow.index(state['last_type'])
                if current_idx + 1 < len(flow):
                    next_type = flow[current_idx + 1]
                    name = [e['name'] for e in (CUSTOMERS + SUPPLIERS) if e['id'] == entity_id][0]
                    advancing_docs.append({"id": entity_id, "name": name, "type": next_type, "role": role})
            except ValueError:
                continue

        # Combine priority docs
        priority_pool = procurement_docs + sales_docs + advancing_docs
        random.shuffle(priority_pool)
        
        # --- REFINED CORE GENERATOR LOOP ---
        for i in range(docs_per_quarter):
            is_long_form = False
            debt_bucket = 0
            p_context = None
            p_name = ""
            
            # 1. IDENTIFY THE ENTITY FIRST
            if i < len(priority_pool):
                p_item = priority_pool[i]
                client_id = p_item['id']
                # Cross-reference to get the full object (needed for profile check)
                client = next((e for e in (CUSTOMERS + SUPPLIERS) if e['id'] == client_id), None)
                bau_type = p_item['type']
                role_type = p_item['role']
            else:
                client = random.choice(active_suppliers) if random.random() < 0.15 else random.choice(active_customers)
                client_id = client['id']
                role_type = "SUPPLIER" if client_id.startswith("SUP_") else "CUSTOMER"
                bau_type = None

            # 2. GLOBAL DEBT PHYSICS (Applies to EVERY document for a RISK customer in 2025+)
            if client_id.startswith("C_") and client.get('profile') == "RISK" and year >= 2025:
                if current_q_score == 20251: debt_bucket = 30
                elif current_q_score == 20252: debt_bucket = 60
                elif current_q_score >= 20253: debt_bucket = 90

            # 3. BRANCH LOGIC: Determine Document Type, Dept, and Focus
            if bau_type: # Handling Sequential Flows (Priority Pool)
                ENTITY_STATE[client_id] = {"last_type": bau_type, "quarter": q_label}
                bau = next(b for b in BAU_MAP if b['type'] == bau_type)
                focus = f"SEQUENTIAL FLOW: {bau_type} for {client['name']} ({client_id})"
                producing_dept = bau['producing']
                interest_group = bau['interest']
                min_sec = bau['min_sec']
                is_long_form = bau['is_long']
                
                # Narrative flavor: Persistent debt impacts routine work
                if debt_bucket >= 60 and bau_type == "Technical Maintenance Log":
                    focus += " | [URGENT: PERFORM MINIMAL REPAIRS ONLY DUE TO OVERDUE BALANCE]"

            elif debt_bucket > 0 and random.random() < 0.35: # Handling Debt Escalations (Memos/Legal)
                producing_dept = random.choice(["Finance", "Legal"])
                focus = f"DEBTOR ESCALATION: {client['name']} ({client_id}) is {debt_bucket} DAYS OVERDUE. Internal coordination required."
                interest_group = ["Finance", "Legal", "Board"]
                min_sec = 60 if debt_bucket == 90 else 30
                is_long_form = False
                # Re-map to a dummy BAU for consistency
                bau = next(b for b in BAU_MAP if b['producing'] == producing_dept)

            elif random.random() < 0.20: # PROJECTS
                active_pool = []
                for p in projects:
                    p_start_score = get_time_score(p.get('start_quarter', '2022-Q1'))
                    p_end_val = p.get('end_quarter', '2026-Q2')
                    p_end_score = get_time_score(normalize_to_q(p_end_val)) if p_end_val != "Ongoing" else 20262
                    
                    if p_start_score <= current_q_score <= p_end_score:
                        active_pool.append(p)
                        
                if active_pool:
                    p_context = random.choice(active_pool)
                    
                    # --- UNIVERSAL PROJECT ENTITY LOCK ---
                    # All project-related work is internal to Data Intelligence B.V.
                    client_id = "DI-INTERNAL"
                    client = {"id": "DI-INTERNAL", "name": "Data Intelligence B.V.", "suffix": "B.V."}
                    role_type = "INTERNAL"
                    
                    focus = f"PROJECT: {p_context['project_name']} | ENTITY: {client['name']} ({client_id}) | {p_context.get('description', '')}"
                    producing_dept = p_context.get('lead_department', 'R&D')
                    interest_group = p_context.get('involved_departments', []) + [producing_dept]
                    
                    # SECURITY OVERRIDE (Marta's Handbook = Level 10)
                    if p_context['project_name'] == "Staff Handbook Development":
                        min_sec = 10
                    elif p_context['project_name'] in ["Shenzhen-Validation", "Sovereign-OS-Hardening", "Board Strategy"]:
                        min_sec = 60
                    else:
                        min_sec = 30
                    is_long_form = True
                else:
                    # Fallback to BAU
                    eligible_bau = [b for b in BAU_MAP if b.get('target') in [role_type, "INTERNAL"]]
                    bau = random.choice(eligible_bau)
                    bau_type, is_long_form, focus, producing_dept, interest_group, min_sec = bau['type'], bau['is_long'], f"BAU: {bau['type']}", bau['producing'], bau['interest'], bau['min_sec']

            else: # STANDARD BAU
                eligible_bau = [b for b in BAU_MAP if b.get('target') in [role_type, "INTERNAL"]]
                bau = random.choice(eligible_bau)
                bau_type, is_long_form, focus, producing_dept, interest_group, min_sec = bau['type'], bau['is_long'], f"BAU: {bau['type']}", bau['producing'], bau['interest'], bau['min_sec']

            # 1. First, define the "Active Staff" for THIS specific quarter
            # We assume your staff objects have 'start_date' and 'end_date' in "YYYY_QX" format
            active_staff_this_quarter = [
                s for s in staff 
                if current_q_score >= get_time_score(normalize_to_q(s.get('start_date', '2022_Q1'))) 
                and (s.get('end_date') is None or current_q_score <= get_time_score(normalize_to_q(s['end_date'])))
            ]

            # 2. Identify who is QUALIFIED (Department Match AND Security >= Document Requirement)
            eligible = [
                s for s in active_staff_this_quarter 
                if s['department'] == producing_dept 
                and int(s.get('security_level', 0)) >= min_sec  # THE FIREWALL
            ]

            # 3. Handle 'Clearance Gaps'
            if not eligible:
                # If a department (e.g., Legal) has NO ONE with high enough clearance for a specific task,
                # we fallback to the highest authority available in the company (Level 100s/Board).
                eligible = [s for s in active_staff_this_quarter if int(s.get('security_level', 0)) >= min_sec]

            # 4. Final Selection
            author = random.choice(eligible)

            metadata = {
                "id": client['id'],
                "customer_name": client['name'],
                "user_id": author['staff_id'],
                "user_department": author['department'],
                "interest_group": list(set(interest_group)),
                "security_level": int(author.get('security_level', 30)),
                "quarter": q_label,
                "debt_bucket": debt_bucket, 
                "age": "current" if year >= 2024 else "archive",
                "country_hint": suffix_to_country.get(client.get('suffix') or client['name'].split()[-1].replace('(', '').replace(')', ''), "?")
            }
            
             # 1. Lore-Critical Guardrail: Hard-Exclude ALL standard BAU from the Lore injection.
            # Only Projects or explicit High-Security/Debtor escalations see the Events.
            is_lore_critical = (not focus.startswith("BAU:") and 
                                (producing_dept in ["Board", "Legal", "R&D", "RANDD"] 
                                 or metadata["security_level"] >= 100 
                                 or "DEBTOR ESCALATION" in focus))

            # --- THE RE-MASTERED PROJECT-ENCODED FIREWALL ---
            raw_events = q_log.get('key_events', [])
            p_name = p_context['project_name'] if p_context else ""
            
            # 1. Project-Matched Event Filtration
            formatted_events = []
            for e in raw_events:
                if isinstance(e, dict):
                    # Only show project-specific lore. ZERO BLEED.
                    if p_name and e.get('project') == p_name: 
                        formatted_events.append(e['text'])
                    elif producing_dept in ["Board", "Legal"] or metadata["security_level"] >= 100:
                        # Board/Legal witness the global status
                        formatted_events.append(e['text'])
                else:
                    # Legacy support for older quarters
                    if is_lore_critical: formatted_events.append(e)

            # 2. Precision Context Injection
            dept_focus = q_log.get('departmental_focus', {})
            local_context = dept_focus.get(producing_dept, "")
            
            if is_lore_critical:
                # Tighten stress to the project-specific mission
                current_friction = PROJECT_STRESS_MAP.get(p_name, "Steady Strategic Alignment")
                context_str = f"Specific Focus: {local_context} | Events: {', '.join(formatted_events)} | Friction: {current_friction}"
            else:
                context_str = f"Operational Context: {local_context or 'Standard BAU Operational Cycle'}"
            
            prompt = (
                f"Generate an internal document for Data Intelligence B.V. as a JSON object.\n"
                f"REQUIRED SCHEMA: {{\"file\": \"Full body text\", \"metadata\": {json.dumps(metadata)}}}\n"
                f"CONTEXT: {q_label} ({context_str}) | AUTHOR: {author['name']} ({author['title']})\n"
                f"FOCUS: {focus}\n"
                f"LENGTH: {'LONG-FORM: up to 5000 tokens.' if is_long_form else 'SHORT-FORM: up to 800 tokens.'}\n"
                f"TONE: {author.get('writing_style')}"
            )

            # PRODUCTION RUN: Writes the formatted prompt request to the JSONL file
            # This file is consumed by Phase 3 (generate_full_documents.py)
            f.write(json.dumps({"request": {"contents": [{"role": "user", "parts": [{"text": prompt}] }], "generationConfig": {"response_mime_type": "application/json", "max_output_tokens": 8192}}}) + "\n")

            if (q_idx * docs_per_quarter + i + 1) % 5000 == 0:
                print(f"📊 Progress: {q_idx * docs_per_quarter + i + 1}/{TOTAL_DOCS} | Quarter: {q_label} | Sample: {focus[:60]}...")

print(f"✅ ORCHESTRATION COMPLETE. 60,000 prompts generated and optimized for the sequential narrative flow.")
