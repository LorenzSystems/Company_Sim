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

# --- FINANCIAL CONTEXT ENGINE ---
# Extract product pricing from DNA for injection into financial document prompts.
_product_lines = core.get('raison_detre', {}).get('product_lines', {})
_legacy_products = {p['name']: p for p in _product_lines.get('legacy_products', [])}
_current_products = {p['name']: p for p in _product_lines.get('current_products', [])}

PRODUCT_PRICES = {
    "Proxima KMS":  _legacy_products.get('Proxima KMS',  {}).get('sale_price_eur', 120000),
    "Trinity KMS":  _current_products.get('Trinity KMS',  {}).get('sale_price_eur', 30000),
    "HyperStore":   _current_products.get('HyperStore',   {}).get('sale_price_eur', 20000),
    "Honeypot":     _current_products.get('Honeypot',     {}).get('sale_price_eur', 10000),
}
PRODUCT_BOM = {
    "Proxima KMS":  _legacy_products.get('Proxima KMS',  {}).get('bill_of_materials_eur', 25000),
    "Trinity KMS":  _current_products.get('Trinity KMS',  {}).get('bill_of_materials_eur', 10000),
    "HyperStore":   _current_products.get('HyperStore',   {}).get('bill_of_materials_eur', 5000),
    "Honeypot":     _current_products.get('Honeypot',     {}).get('bill_of_materials_eur', 2000),
}
SERVICE_CONTRACT_ANNUAL = 5000   # Legacy maintenance contract annual rate (per unit)
AURA_CONTRACT_MONTHLY = 15000    # Aura-Global marketing contract monthly rate

# Supplier component catalogue for inbound invoice / PO context
SUPPLIER_CATALOGUE = {
    s['name']: s.get('components', []) for s in dna_suppliers
}

# Financial document types that require pricing/financial constraints injection
FINANCIAL_DOC_TYPES = {
    "Invoice",
    "Sales Order",
    "Delivery Note",
    "Supplier Invoice (Inbound)",
    "Purchase Order",
    "Logistics Component Receipt",
    "Sales Commission Payment",
    "Maintenance Contract Invoice",
    "Contract Partner Invoice (Inbound)",
}

def build_financial_constraints(bau_type, q_label, q_turnover, year, supplier_name=None):
    """
    Builds a FINANCIAL CONSTRAINTS block for injection into financial document prompts.
    Provides the LLM with quarter-specific pricing anchors so generated documents
    have internally consistent, realistic financial figures.
    """
    is_proxima_era = year < 2025
    is_transition = year == 2025

    if bau_type in ("Invoice", "Sales Order", "Delivery Note"):
        if is_proxima_era:
            product_context = (
                f"Product Era: Proxima KMS (sole product). "
                f"Unit sale price: €{PRODUCT_PRICES['Proxima KMS']:,}. "
                f"Legacy Lexicore maintenance contracts also generate recurring revenue at ~€{SERVICE_CONTRACT_ANNUAL:,}/year per contract."
            )
        elif is_transition:
            product_context = (
                f"Product Era: TRANSITION — Proxima KMS being phased out, Trinity System being introduced. "
                f"Proxima KMS: €{PRODUCT_PRICES['Proxima KMS']:,} (last units). "
                f"Trinity KMS: €{PRODUCT_PRICES['Trinity KMS']:,}. "
                f"HyperStore add-on: €{PRODUCT_PRICES['HyperStore']:,}. "
                f"Honeypot security add-on: €{PRODUCT_PRICES['Honeypot']:,}. "
                f"Service contracts: ~€{SERVICE_CONTRACT_ANNUAL:,}/year per unit."
            )
        else:
            product_context = (
                f"Product Era: Trinity System (primary product line). "
                f"Trinity KMS: €{PRODUCT_PRICES['Trinity KMS']:,}. "
                f"HyperStore add-on: €{PRODUCT_PRICES['HyperStore']:,}. "
                f"Honeypot security add-on: €{PRODUCT_PRICES['Honeypot']:,}. "
                f"Full Trinity System bundle (KMS+HyperStore+Honeypot): €{PRODUCT_PRICES['Trinity KMS'] + PRODUCT_PRICES['HyperStore'] + PRODUCT_PRICES['Honeypot']:,}. "
                f"Service contracts: ~€{SERVICE_CONTRACT_ANNUAL:,}/year per unit."
            )
        return (
            f"FINANCIAL CONSTRAINTS: Quarter target turnover ~€{q_turnover:,}. "
            f"{product_context} "
            f"Documents must use these exact prices. Do not invent product names or prices."
        )

    elif bau_type in ("Purchase Order", "Supplier Invoice (Inbound)", "Logistics Component Receipt"):
        components = SUPPLIER_CATALOGUE.get(supplier_name, ["hardware components"])
        components_str = ", ".join(components) if components else "hardware components"
        if is_proxima_era:
            bom_ref = f"Proxima KMS BOM: ~€{PRODUCT_BOM['Proxima KMS']:,}/unit total across all suppliers."
        else:
            bom_ref = (
                f"Trinity System BOM per unit: Trinity KMS ~€{PRODUCT_BOM['Trinity KMS']:,}, "
                f"HyperStore ~€{PRODUCT_BOM['HyperStore']:,}, Honeypot ~€{PRODUCT_BOM['Honeypot']:,}."
            )
        return (
            f"FINANCIAL CONSTRAINTS: Supplier '{supplier_name}' supplies: {components_str}. "
            f"{bom_ref} "
            f"Invoice/PO amounts must be consistent with component quantities ordered for target quarter turnover ~€{q_turnover:,}. "
            f"Do not invent supplier names or unrelated products."
        )

    elif bau_type == "Maintenance Contract Invoice":
        maint_revenue_pct = 22
        q_maint_revenue = int(q_turnover * maint_revenue_pct / 100)
        # Annual contract at €5k/year = €1,250/quarter per unit
        q_contract_rate = SERVICE_CONTRACT_ANNUAL // 4
        implied_contracts = max(1, q_maint_revenue // q_contract_rate)
        return (
            f"FINANCIAL CONSTRAINTS: Legacy Maintenance Contracts (Lexicore & Proxima KMS units) represent ~{maint_revenue_pct}% of total revenue. "
            f"Quarter target turnover ~\u20ac{q_turnover:,} \u2192 maintenance revenue this quarter ~\u20ac{q_maint_revenue:,}. "
            f"Annual contract rate per unit: \u20ac{SERVICE_CONTRACT_ANNUAL:,}/year (\u20ac{q_contract_rate:,}/quarter). "
            f"Implied active maintenance contracts this quarter: ~{implied_contracts}. "
            f"This invoice covers one customer's quarterly maintenance billing (\u20ac{q_contract_rate:,}) for their installed Lexicore or Proxima KMS unit. "
            f"Do not invent product names or prices."
        )

    elif bau_type == "Sales Commission Payment":
        commission_rate = 0.05  # 5% of deal value
        if is_proxima_era:
            typical_commission = int(PRODUCT_PRICES['Proxima KMS'] * commission_rate)
            product_ref = f"Proxima KMS deal value €{PRODUCT_PRICES['Proxima KMS']:,}"
        else:
            typical_commission = int(PRODUCT_PRICES['Trinity KMS'] * commission_rate)
            product_ref = f"Trinity KMS deal value €{PRODUCT_PRICES['Trinity KMS']:,}"
        return (
            f"FINANCIAL CONSTRAINTS: Sales commission at ~{int(commission_rate*100)}% of deal value. "
            f"Typical payment: ~€{typical_commission:,} per closed deal ({product_ref}). "
            f"Quarter target turnover ~€{q_turnover:,}."
        )

    elif bau_type == "Contract Partner Invoice (Inbound)":
        # Aura-Global: €15,000/month = €45,000/quarter, active 2022-Q1 to 2026-Q1 (terminated after)
        # Logi-Flow B.V.: Variable based on shipment volume (~2-3% of quarterly turnover)
        aura_quarterly = AURA_CONTRACT_MONTHLY * 3  # €45,000
        q_time_score = get_time_score(q_label)
        aura_active = 20221 <= q_time_score <= 20261  # 2022 Q1 through 2026 Q1
        logiflow_rate = 0.025  # ~2.5% of turnover for logistics
        logiflow_estimate = int(q_turnover * logiflow_rate)
        if aura_active:
            return (
                f"FINANCIAL CONSTRAINTS: Contract partner inbound invoice. "
                f"Aura-Global marketing contract: €{AURA_CONTRACT_MONTHLY:,}/month = €{aura_quarterly:,}/quarter "
                f"(active through 2026-Q1, then terminated). "
                f"Logi-Flow B.V. logistics: variable based on shipment volume, typically €{logiflow_estimate:,}-€{int(logiflow_estimate*1.3):,} this quarter. "
                f"Use Aura-Global amount for marketing contract invoices, Logi-Flow range for logistics invoices. "
                f"Do not invent other contract partner names or amounts."
            )
        else:
            return (
                f"FINANCIAL CONSTRAINTS: Contract partner inbound invoice. "
                f"Aura-Global marketing contract TERMINATED (no invoices after 2026-Q1). "
                f"Logi-Flow B.V. logistics: variable based on shipment volume, typically €{logiflow_estimate:,}-€{int(logiflow_estimate*1.3):,} this quarter. "
                f"Only Logi-Flow invoices should appear now. "
                f"Do not invent other contract partner names or amounts."
            )

    return ""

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

# --- LEGACY INSTALLED BASE (Pre-2022 Maintenance Contracts) ---
# The DNA states legacy maintenance contracts provide 22% of revenue.
# We need to materialize the implied installed base of Lexicore/Proxima units.
# Calculation: (Q1 2022 turnover × 22%) ÷ €1,250/quarter = implied contracts
_first_q_turnover = logs[0].get('financial_summary', {}).get('turnover_approx_eur', 750000) if logs else 750000
_q1_maint_revenue = _first_q_turnover * 0.22
SERVICE_CONTRACT_QUARTERLY = SERVICE_CONTRACT_ANNUAL // 4  # €1,250
_implied_legacy_contracts = int(_q1_maint_revenue / SERVICE_CONTRACT_QUARTERLY)

# Generate LEGACY_CUSTOMERS - these are pre-existing customers with maintenance contracts
LEGACY_CUSTOMERS = []
for i in range(_implied_legacy_contracts):
    lc_id = f"LC_{i+1:04d}"
    name = generate_name()
    LEGACY_CUSTOMERS.append({
        "id": lc_id,
        "name": name,
        "industry": random.choice(SME_INDUSTRIES),
        "segment": random.choice(["Enterprise", "Mid-Market"]),
        "acquired_quarter": f"{random.randint(2015, 2021)}-Q{random.randint(1, 4)}",  # Pre-2022
        "profile": "RELIABLE",  # Legacy customers are stable
        "product": random.choice(["Lexicore KMS", "Proxima KMS"]),
        "country_code": suffix_to_country.get(name.split()[-1], "EU")
    })

print(f"✅ Generated {_implied_legacy_contracts} Legacy Customers (pre-2022 installed base for maintenance revenue)")
 
# --- 5. MATERIALIZE ENTITIES FOR SQL HARVESTING ---
simulation_state = {
    "generated_at": "2026-03-31", # Today's Forensic Cycle
    "customers": CUSTOMERS,
    "prospects": PROSPECTS,
    "suppliers": SUPPLIERS,
    "contracts": CONTRACTS,
    "legacy_customers": LEGACY_CUSTOMERS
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
    {"type": "Maintenance Contract Invoice", "producing": "Finance", "min_sec": 30, "interest": ["Finance", "Operations"], "target": "CUSTOMER", "is_long": False},
    {"type": "Contract / T&C Draft", "producing": "Legal", "min_sec": 60, "interest": ["Legal", "Finance", "Sales"], "target": "CUSTOMER", "is_long": True},
    {"type": "Supplier Invoice (Inbound)", "producing": "Finance", "min_sec": 30, "interest": ["Finance", "Operations"], "target": "SUPPLIER", "is_long": False},
    {"type": "Purchase Order", "producing": "Finance", "min_sec": 30, "interest": ["Finance", "Operations"], "target": "SUPPLIER", "is_long": False},
    {"type": "Logistics Component Receipt", "producing": "Operations", "min_sec": 30, "interest": ["Operations", "Finance"], "target": "SUPPLIER", "is_long": False},
    {"type": "Bill of Materials (BOM)", "producing": "Operations", "min_sec": 30, "interest": ["Operations", "Finance", "R&D"], "target": "INTERNAL", "is_long": False},
    {"type": "Sales Commission Payment", "producing": "Finance", "min_sec": 60, "interest": ["Finance", "Sales", "HR"], "target": "INTERNAL", "is_long": False},
    {"type": "Board Strategy / Performance Review", "producing": "Board", "min_sec": 100, "interest": ["Board"], "target": "INTERNAL", "is_long": True},
    {"type": "Marketing Performance Review", "producing": "Sales", "min_sec": 30, "interest": ["Sales", "Finance"], "target": "CONTRACT", "is_long": False},
    {"type": "Logistics Audit / SLA Check", "producing": "Operations", "min_sec": 30, "interest": ["Operations", "Finance"], "target": "CONTRACT", "is_long": False},
    {"type": "Contract Partner Invoice (Inbound)", "producing": "Finance", "min_sec": 30, "interest": ["Finance", "Operations"], "target": "CONTRACT", "is_long": False},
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
    "CONTRACT": ["Marketing Performance Review", "Logistics Audit / SLA Check", "Contract Partner Invoice (Inbound)"]
}
# NOTE: "Maintenance Contract Invoice" removed from CUSTOMER flow because:
# 1. New units have 1-year warranty before maintenance starts (would be 2023-2027, mostly outside sim)
# 2. Legacy maintenance (pre-2022 units) handled by post-quarter filler at 100% coverage

# Unit Prices for Projections
PRICES = {
    "PROXIMA": 120000,
    "TRINITY": 80000 # Combined KMS + Hyper + Honey
}

print(f"🏗️  Generating {TOTAL_DOCS} work orders...")

# --- 5. SEQUENTIAL ENGINE: CORE LOGIC ---

def get_target_units(q_log):
    # The log is now passed directly, no need for core['timeline']
    fin = q_log.get('financial_summary', {})
    turnover = fin.get('turnover_approx_eur') or fin.get('turnover_eur', 0)
    year = int(q_log['quarter'].split('-')[0]) # Note the hyphen swap
    price = PRICES["PROXIMA"] if year < 2025 else PRICES["TRINITY"]
    # Strip maintenance revenue (22%) — service contracts require no hardware procurement.
    # Only hardware revenue drives actual unit builds and therefore Purchase Orders.
    MAINTENANCE_PCT = 0.22
    hw_turnover = int(turnover * (1 - MAINTENANCE_PCT))
    # CHAIN_MULTIPLIER: scales hardware unit count up to a document-volume target.
    # 1 real unit sale seeds a 5-step customer chain. Without scaling, only ~6-18
    # chains are seeded per quarter, producing <5% financial docs. A multiplier of
    # 3 seeds ~18-54 chains/quarter, giving a realistic financial doc density.
    CHAIN_MULTIPLIER = 3
    return max(1, (hw_turnover // price) * CHAIN_MULTIPLIER)

# Pre-calculate targets for all quarters
TARGETS = {q_log['quarter']: get_target_units(q_log) for q_log in logs}

with open(OUTPUT_FILE, "w") as f:
    num_quarters = len(logs)
    docs_per_quarter = TOTAL_DOCS // num_quarters
    
    # Track maintenance invoices generated per quarter for 100% coverage target
    q_maint_count = {}
    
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
            if not active_customers:
                break
            c = random.choice(active_customers)
            sales_docs.append({"id": c['id'], "name": c['name'], "type": "Sales Order", "role": "CUSTOMER"})

        # 3. CONTRACT INVOICES: Generate inbound invoices from contract partners
        # Aura-Global: €15k/month = €45k/quarter (active through 2026-Q1, then terminated)
        # Logi-Flow B.V.: Variable logistics costs (~2.5% of quarterly turnover)
        contract_docs = []
        aura_active = current_q_score <= 20261  # Active through 2026 Q1
        for contract in CONTRACTS:
            if contract['name'] == "Aura-Global" and aura_active:
                contract_docs.append({"id": contract['id'], "name": contract['name'], "type": "Contract Partner Invoice (Inbound)", "role": "CONTRACT"})
            elif contract['name'] == "Logi-Flow B.V.":
                contract_docs.append({"id": contract['id'], "name": contract['name'], "type": "Contract Partner Invoice (Inbound)", "role": "CONTRACT"})

        # 4. LEGACY MAINTENANCE: Generate invoices for pre-2022 installed base
        # Calculate required maintenance invoices for this quarter based on 22% revenue target
        legacy_maint_docs = []
        _fin = q_log.get('financial_summary', {})
        _q_turnover = _fin.get('turnover_approx_eur') or _fin.get('turnover_eur', 0)
        _q_maint_revenue = _q_turnover * 0.22
        _q_maint_contracts_needed = max(1, int(_q_maint_revenue / SERVICE_CONTRACT_QUARTERLY))
        # Sample from legacy customers (limit to available, with some churn simulation)
        _available_legacy = [lc for lc in LEGACY_CUSTOMERS if random.random() > 0.05]  # 5% annual churn
        if _available_legacy:
            for _ in range(min(_q_maint_contracts_needed, len(_available_legacy))):
                lc = random.choice(_available_legacy)
                legacy_maint_docs.append({"id": lc['id'], "name": lc['name'], "type": "Maintenance Contract Invoice", "role": "CUSTOMER"})

        # 5. ADVANCE FLOWS: Advance existing chains
        advancing_docs = []
        for entity_id, state in list(ENTITY_STATE.items()):
            role = "SUPPLIER" if entity_id.startswith("SUP_") else "CUSTOMER"
            flow = FLOWS[role]
            try:
                current_idx = flow.index(state['last_type'])
                if current_idx + 1 < len(flow):
                    next_type = flow[current_idx + 1]
                    name = next((e['name'] for e in (CUSTOMERS + SUPPLIERS + LEGACY_CUSTOMERS) if e['id'] == entity_id), None)
                    if name is None:
                        print(f"⚠️ Entity {entity_id} not found in entity lists, skipping advancement")
                        continue
                    advancing_docs.append({"id": entity_id, "name": name, "type": next_type, "role": role})
            except ValueError:
                continue

        # Combine priority docs — cap at 35% of quarter slots so narrative/project
        # docs always have room. Financial density targets ~25% of total corpus.
        # NOTE: Maintenance invoices are handled by post-quarter filler for 100% coverage
        priority_pool = procurement_docs + sales_docs + contract_docs + advancing_docs
        random.shuffle(priority_pool)
        max_priority = int(docs_per_quarter * 0.35)
        priority_pool = priority_pool[:max_priority]
        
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
                client = next((e for e in (CUSTOMERS + SUPPLIERS + CONTRACTS + LEGACY_CUSTOMERS) if e['id'] == client_id), None)
                bau_type = p_item['type']
                role_type = p_item['role']
            else:
                # Guard against empty entity pools
                if not active_customers and not active_suppliers:
                    continue
                elif not active_customers:
                    client = random.choice(active_suppliers)
                elif not active_suppliers:
                    client = random.choice(active_customers)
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
                
                # Track maintenance invoice count if it appears in priority pool
                if bau_type == "Maintenance Contract Invoice":
                    q_maint_count[q_label] = q_maint_count.get(q_label, 0) + 1
                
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
                    # Fallback to BAU (exclude Maintenance Contract Invoice - handled by filler)
                    eligible_bau = [b for b in BAU_MAP if b.get('target') in [role_type, "INTERNAL"] and b['type'] != "Maintenance Contract Invoice"]
                    bau = random.choice(eligible_bau)
                    bau_type, is_long_form, focus, producing_dept, interest_group, min_sec = bau['type'], bau['is_long'], f"BAU: {bau['type']}", bau['producing'], bau['interest'], bau['min_sec']

            else: # STANDARD BAU (exclude Maintenance Contract Invoice - handled by filler)
                eligible_bau = [b for b in BAU_MAP if b.get('target') in [role_type, "INTERNAL"] and b['type'] != "Maintenance Contract Invoice"]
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
            
            # 1. Lore-Critical Guardrail: Hard-Exclude ALL standard BAU AND financial
            # sequential-flow docs from the Lore injection. Financial docs get their own
            # FINANCIAL CONSTRAINTS block instead.
            _is_financial_doc = (bau_type in FINANCIAL_DOC_TYPES and focus.startswith("SEQUENTIAL FLOW:"))
            is_lore_critical = (not focus.startswith("BAU:") and
                                not _is_financial_doc and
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
            elif _is_financial_doc:
                # Financial docs get quarter-specific pricing constraints, not narrative lore
                _supplier_name = client['name'] if role_type == "SUPPLIER" else None
                _fin = q_log.get('financial_summary', {})
                _q_turnover = _fin.get('turnover_approx_eur') or _fin.get('turnover_eur', 0)
                context_str = build_financial_constraints(bau_type, q_label, _q_turnover, year, _supplier_name)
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
        
        # --- POST-QUARTER MAINTENANCE FILLER ---
        # Generate exactly the expected number of maintenance invoices for 100% coverage
        _fin = q_log.get('financial_summary', {})
        _q_turnover = _fin.get('turnover_approx_eur') or _fin.get('turnover_eur', 0)
        _exp_maint_contracts = int(_q_turnover * 0.22 / SERVICE_CONTRACT_QUARTERLY)
        
        if _exp_maint_contracts > 0 and LEGACY_CUSTOMERS:
            # Generate exactly the expected number of maintenance invoices
            for _ in range(_exp_maint_contracts):
                lc = random.choice(LEGACY_CUSTOMERS)
                
                # Build maintenance invoice prompt
                _eligible_finance = [s for s in staff if s['department'] == 'Finance' and int(s.get('security_level', 0)) >= 30]
                if not _eligible_finance:
                    print(f"   ⚠️ No eligible Finance staff for maintenance invoice in {q_label}, skipping...")
                    continue
                _author = random.choice(_eligible_finance)
                _metadata = {
                    "id": lc['id'],
                    "customer_name": lc['name'],
                    "user_id": _author['staff_id'],
                    "user_department": "Finance",
                    "interest_group": ["Finance", "Operations"],
                    "security_level": 30,
                    "quarter": q_label,
                    "debt_bucket": 0,
                    "age": "current" if year >= 2024 else "archive",
                    "country_hint": lc.get('country_code', "?")
                }
                
                _context = build_financial_constraints("Maintenance Contract Invoice", q_label, _q_turnover, year)
                _focus = f"SEQUENTIAL FLOW: Maintenance Contract Invoice for {lc['name']} ({lc['id']})"
                
                _prompt = (
                    f"Generate an internal document for Data Intelligence B.V. as a JSON object.\n"
                    f"REQUIRED SCHEMA: {{\"file\": \"Full body text\", \"metadata\": {json.dumps(_metadata)}}}\n"
                    f"CONTEXT: {q_label} ({_context}) | AUTHOR: {_author['name']} ({_author['title']})\n"
                    f"FOCUS: {_focus}\n"
                    f"LENGTH: SHORT-FORM: up to 800 tokens.\n"
                    f"TONE: {_author.get('writing_style')}"
                )
                
                f.write(json.dumps({"request": {"contents": [{"role": "user", "parts": [{"text": _prompt}] }], "generationConfig": {"response_mime_type": "application/json", "max_output_tokens": 8192}}}) + "\n")
                
            print(f"   ↳ Added {_exp_maint_contracts} maintenance invoices for {q_label}")

print(f"✅ ORCHESTRATION COMPLETE. {TOTAL_DOCS} work orders + maintenance filler generated.")
