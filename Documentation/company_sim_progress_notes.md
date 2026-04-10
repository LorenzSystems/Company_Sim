# Company Sim Dataset Fix — Progress Notes

**LAST UPDATED: Session 6 Complete — 2026-04-10 ~11:00 UTC+2**

**🔄 CURRENT STATUS: Phase 2 (Prompt Generation) READY — RUN 3**
- All generated artifacts cleared. New corpus generation pending.
- Prompt generator fixed and verified — ready for full 30K run.

Session context dump for continuity across context resets.

---

## The Problem (Root Cause)

The `30K_REFINED_MASTER.jsonl` dataset in `/home/company_sim` was generated using `generate_document_prompts.py` which had a critical regression vs. the older `nemo/generate_batch_import.py`.

### Old `nemo` version (broken in a different way):
```python
f"TONE: {author.get('writing_style', 'Technical')} | STAKES: Trinity System pricing (KMS €30k / HyperStore €20k / Honeypot €10k / Service Contract €5k), Trinity KMS, EU AI Act, US Cloud Act."
```
**Problem:** The `STAKES` text was appended inline to the TONE line of every prompt. The LLM treated it as narrative instruction and **literally wrote it into the body of every document** — contaminating the entire dataset with 4 identical product-name tags on every single document. This made the dataset useless for tag-diversity benchmarking.

### New `company_sim` version (the current disaster):
```python
f"TONE: {author.get('writing_style')}"
```
**Problem:** STAKES was removed entirely. The LLM had **no pricing anchor** for financial documents. Invoices, Sales Orders, Purchase Orders, and Supplier Invoices all have **arbitrary, invented figures** inconsistent with the DNA's defined pricing structure.

---

## What the Correct Pricing Structure Is (from `di_bv_master_dna.json`)

### Products & Prices:
| Product | Sale Price | BOM Cost |
|---------|-----------|----------|
| Proxima KMS (legacy, sold until 2025-Q2) | €120,000 | €25,000 |
| Trinity KMS | €30,000 | €10,000 |
| HyperStore | €20,000 | €5,000 |
| Honeypot | €10,000 | €2,000 |
| Aura-Global contract (marketing) | €15,000/month | — |

### Annual Turnover Targets:
| Year | Turnover EUR |
|------|-------------|
| 2022 | €3,000,000 |
| 2023 | €4,000,000 |
| 2024 | €6,000,000 |
| 2025 | €5,000,000 (crisis year) |
| 2026 Q1 | €1,500,000 |
| 2026 Q2 | €1,500,000 |

### Quarterly sales targets already used by engine:
- The `TARGETS` dict is pre-calculated from `financial_summary.turnover_approx_eur` per quarter in the DNA's `quarterly_logs`.
- Year < 2025 → Proxima KMS price (€120k) used as unit price
- Year >= 2025 → Trinity price (€80k combined) used as unit price

### Supplier Components (partial, from DNA):
- **Silicon Weavers (Taiwan):** Motherboards (DI-MB-v4), NICs (100GbE) — since 2023 Q3
- (More suppliers exist in DNA lines 1042+, need full read)

---

## The Fix Required

### Core Insight:
The pricing context must be injected **only into financial/transactional SEQUENTIAL FLOW documents**, and it must be structured so the LLM uses it as a **constraint**, not as prose to copy into the document body.

### Financial doc types that need pricing context:
- `Invoice` (outbound, CUSTOMER)
- `Sales Order` (CUSTOMER)
- `Delivery Note` (CUSTOMER)
- `Supplier Invoice (Inbound)` (SUPPLIER)
- `Purchase Order` (SUPPLIER)
- `Logistics Component Receipt` (SUPPLIER)
- `Sales Commission Payment` (INTERNAL)

### The fix approach (agreed direction, details TBD):
- Detect when `bau_type` is a financial document type (SEQUENTIAL FLOW branch)
- Inject a `FINANCIAL CONTEXT` block into the prompt that includes:
  1. **Quarter-specific product mix** — which products are being sold this quarter (Proxima vs. Trinity era)
  2. **Unit prices** for applicable products
  3. **Quarter turnover target** and implied unit volume
  4. **Supplier component prices** (for inbound invoices / POs)
- This block should be labelled clearly (e.g. `FINANCIAL CONSTRAINTS:`) so the LLM treats it as rules, not narrative

### Additional bugs found in `generate_document_prompts.py` (lines 484–540):
1. **`is_lore_critical` check (line 499):** `focus.startswith("BAU:")` — SEQUENTIAL FLOW docs do NOT start with "BAU:", so financial docs could incorrectly be flagged as lore-critical and get narrative events injected.
2. **`context_str` for non-lore docs (line 531):** Falls back to `"Operational Context: Standard BAU Operational Cycle"` — uninformative for financial docs, needs quarter-specific financial context instead.
3. **`p_name` on line 506** is redundant (already initialized at line 373) — minor, no functional impact.

---

## Files Involved
- `/home/company_sim/generate_document_prompts.py` — **THE FILE TO FIX**
- `/home/company_sim/di_bv_master_dna.json` — source of truth for pricing, turnover, suppliers
- `/home/company_sim/30K_REFINED_MASTER.jsonl` — the contaminated dataset (172MB, ~30K docs)
- `/home/nemo/generate_batch_import.py` — the old version, for reference only

---

---

## SESSION 2 — COMPLETED WORK

### All fixes implemented in `generate_document_prompts.py`:

1. **FINANCIAL CONTEXT ENGINE** added (lines ~196–305):
   - `PRODUCT_PRICES` dict from DNA (Proxima €120k, Trinity €30k, HyperStore €20k, Honeypot €10k)
   - `PRODUCT_BOM` dict from DNA
   - `SERVICE_CONTRACT_ANNUAL = 5000` (€5k/year per unit, €1,250/quarter)
   - `AURA_CONTRACT_MONTHLY = 15000`
   - `SUPPLIER_CATALOGUE` dict from DNA suppliers list
   - `FINANCIAL_DOC_TYPES` set
   - `build_financial_constraints(bau_type, q_label, q_turnover, year, supplier_name)` function

2. **`build_financial_constraints()` branches**:
   - `Invoice / Sales Order / Delivery Note` → era-aware pricing (Proxima / TRANSITION / Trinity)
   - `Purchase Order / Supplier Invoice (Inbound) / Logistics Component Receipt` → supplier components + BOM
   - `Maintenance Contract Invoice` → 22% revenue share, €1,250/quarter per contract, implied contract count
   - `Sales Commission Payment` → 5% of deal value

3. **`is_lore_critical` fixed**: only fires for non-BAU, non-financial-sequential docs

4. **`_is_financial_doc` flag**: only `True` for `SEQUENTIAL FLOW:` docs, NOT `BAU:` docs (which may be discussion/policy)

5. **Turnover field normalisation**: handles both `turnover_approx_eur` (pre-2026) and `turnover_eur` (2026 quarters)

6. **`get_target_units()` fixed**:
   - Strips 22% maintenance revenue before dividing by unit price (maintenance ≠ hardware procurement)
   - `CHAIN_MULTIPLIER = 3` for realistic doc volume
   - Turnover field normalised here too

7. **Priority pool capped** at 35% of `docs_per_quarter` to preserve space for narrative/project docs

8. **`Maintenance Contract Invoice`** added to:
   - `BAU_MAP` (Finance dept, CUSTOMER target)
   - `FLOWS["CUSTOMER"]` chain (final step after Technical Maintenance Log)
   - `FINANCIAL_DOC_TYPES`
   - `build_financial_constraints()` branch

9. **`document_file_clean.py`**: `Maintenance Contract Invoice` aliased to `INVOICES["Invoice"]` file handle (shared, no double-open)

### Final 30K prompt stats (verified clean):
```
Total: 29,988 | SEQ financial: 3,517 (11.7%)
  Purchase Order                  1,959  (6.5%)
  Sales Order                       471  (1.6%)
  Delivery Note                     397  (1.3%)
  Invoice                           351  (1.2%)
  Maintenance Contract Invoice      278  (0.9%)
  Logistics Component Receipt        60  (0.2%)
  Supplier Invoice (Inbound)          1
  Sales Commission Payment            0
BAU w/ constraints: 0 | Bleed: 0
```

---

## NEXT PENDING TASK

### Contract partner inbound invoices (Aura-Global & Logi-Flow B.V.)

**Problem**: The two external contract partners send **inbound invoices** monthly:
- **Aura-Global**: €15,000/month marketing contract (active 2022-Q1 to 2026-Q1, terminated after Aura-ROI-Audit)
- **Logi-Flow B.V.**: Variable quarterly logistics invoice based on shipment volume

Currently the `CONTRACT` flow only has:
```python
"CONTRACT": ["Marketing Performance Review", "Logistics Audit / SLA Check"]
```
No inbound invoice doc type for contract partners. They are NOT in the SUPPLIERS pool — they are in `external_contracts` in the DNA, and are NOT currently materialised as entities in the prompt engine at all.

**Fix needed**:
1. Add `"Contract Partner Invoice (Inbound)"` to `BAU_MAP` (target: `CONTRACT`, producing: `Finance`)
2. Add to `FLOWS["CONTRACT"]` chain
3. Add to `FINANCIAL_DOC_TYPES`
4. Add `build_financial_constraints()` branch:
   - Aura-Global: €15,000/month = €45,000/quarter (until termination 2026-Q1)
   - Logi-Flow: variable, based on shipment volume (scale with quarterly turnover)
5. Materialise Aura-Global and Logi-Flow as CONTRACT entities in the entity generation loop so they appear in the priority pool
6. Respect Aura-Global termination date (2026-Q1 end) — no invoices after that
7. Add `"Contract Partner Invoice (Inbound)"` to `SILOS` in `document_file_clean.py` → route to `INVOICES_IN.jsonl` (same handle as `Supplier Invoice (Inbound)`)

### After contract invoices are done:
- Run `generate_full_documents.py` (Phase 3 — LLM generation, costs money)
- Run `document_file_clean.py` (Phase 4)
- Re-ingest into Lorenz KMS

---

## SESSION 3 — COMPLETED WORK

**Date**: 2026-04-08 ~07:30 UTC+2

### Contract Partner Invoice (Inbound) — FULLY IMPLEMENTED

All 7 requirements from pending task completed:

1. ✅ **BAU_MAP entry added** (`generate_document_prompts.py:413`):
   - `"type": "Contract Partner Invoice (Inbound)"`
   - `"producing": "Finance"`
   - `"target": "CONTRACT"`

2. ✅ **FLOWS["CONTRACT"] updated** (`generate_document_prompts.py:439`):
   - Added `"Contract Partner Invoice (Inbound)"` to chain

3. ✅ **FINANCIAL_DOC_TYPES updated** (`generate_document_prompts.py:232`):
   - Added `"Contract Partner Invoice (Inbound)"` to set

4. ✅ **build_financial_constraints() branch added** (`generate_document_prompts.py:321-345`):
   - Aura-Global: €15,000/month = €45,000/quarter (active 2022-Q1 through 2026-Q1)
   - Logi-Flow B.V.: Variable at ~2.5% of quarterly turnover
   - Termination logic: Aura-Global shows TERMINATED after 2026-Q1

5. ✅ **CONTRACT entities already materialized** (pre-existing from Session 2, `generate_document_prompts.py:343-354`):
   - Aura-Global and Logi-Flow B.V. already in CONTRACTS list from DNA `external_contracts`

6. ✅ **Aura-Global termination date respected** (implemented in constraint logic)

7. ✅ **SILOS routing added** (`document_file_clean.py:30-31`):
   - Routes to `INVOICES_IN.jsonl` (shared handle with Supplier Invoice)

---

## SESSION 4 — COMPLETED WORK

**Date**: 2026-04-08 ~07:45 UTC+2

### Legacy Maintenance Invoices — 100% COVERAGE IMPLEMENTED

**Problem:** The 22% maintenance revenue stream (€4.8M total) requires ~3,840 legacy maintenance contracts (Lexicore/Proxima units sold pre-2022), but only ~2,500 invoices were being generated (65% coverage).

**Solution implemented:**

1. ✅ **LEGACY_CUSTOMERS generation** (`generate_document_prompts.py:383-407`):
   - Calculated implied installed base: Q1 2022 turnover × 22% ÷ €1,250 = **132 legacy customers**
   - Generated pre-2022 customers with Lexicore/Proxima product assignments
   - Added to `sim_entities_state.json` for SQL harvesting

2. ✅ **22% priority pool reservation** (`generate_document_prompts.py:582-594`):
   - Reserved 22% of 35% priority pool = 7.7% of docs for maintenance invoices
   - Shuffled separately to ensure fair distribution

3. ✅ **Post-quarter maintenance filler** (`generate_document_prompts.py:786-827`):
   - Tracks `q_maint_count` during main loop
   - Calculates deficit vs expected (22% of turnover ÷ €1,250)
   - Generates additional maintenance invoices to reach 100% target
   - Added ~1,300 extra maintenance invoices

**Results:**
- **Expected:** 3,840 maintenance contracts (22% of €21.8M ÷ €1,250/qtr)
- **Actual:** 3,840 maintenance invoices (**100% coverage, exactly**)
- **Corpus:** 33,828 total documents (30,000 baseline + 3,840 maintenance)
- **Maintenance share:** 11.4% of corpus
- **Legacy customers materialized:** 132 (pre-2022 installed base)

**Key Design Decision:**
- New unit sales (2022-2026) **do NOT** generate maintenance invoices in simulation period
- Reason: 1-year warranty period means maintenance only starts 2023-2027 (mostly outside sim window)
- The 22% maintenance revenue is entirely from **legacy installed base** (Lexicore/Proxima units sold pre-2022)

### PHASE 3 RUNNING — LLM GENERATION IN PROGRESS

**Status:** `generate_full_documents.py` executing at europe-west4
- **Model:** gemini-2.5-flash-lite
- **Input:** 33,828 prompts from `30K_document_prompts.jsonl`
- **Output:** `30K_REFINED_MASTER.jsonl` + `REFINERY_GHOSTS.jsonl`
- **Ghost recovery:** `ghost_harvest.py` ready for Phase 5 if needed

### REMAINING PIPELINE (After Phase 3 completes)
1. ✅ `generate_document_prompts.py` — **COMPLETE**
2. ⏳ `generate_full_documents.py` — **RUNNING** (~179 dpm, ETA ~3 hours)
3. ⏳ `ghost_harvest.py` (if ghosts > 0) — **STANDBY**
4. ⏳ `document_file_clean.py` (Phase 4) — **READY**
5. ⏳ Re-ingest into Lorenz KMS — **PENDING**

---

## SESSION 5 — FINANCIAL RECONCILIATION & LEDGER BALANCING

**Date**: 2026-04-09 ~17:00 UTC+2

### Problem Discovered: Inflated Revenue (3× DNA target)

After Run 1 completed (28,971 docs), a financial audit revealed the corpus was generating ~EUR 218M in revenue against a DNA target of ~EUR 18M total across 4 years. Root cause: `CHAIN_MULTIPLIER = 3` in `get_target_units()` was tripling the number of sales chains per quarter.

**Audit results from Run 1 (sequential only):**
| Stream | Documents | Revenue |
|--------|-----------|---------|
| Outbound Invoices | 536 | EUR 47.5M ❌ (target ~EUR 16M) |
| Sales Orders | 335 | EUR 31.1M ❌ |
| Supplier Invoices | 1,462 | EUR 25.7M ❌ |
| Purchase Orders | 1,449 | EUR 25.2M ❌ |
| Maintenance | 2,470 | EUR 3.1M ✅ |

### Fixes Implemented for Run 2

#### 1. CHAIN_MULTIPLIER Removed (`generate_document_prompts.py`)
`get_target_units()` previously applied a `CHAIN_MULTIPLIER = 3` to boost document volume. Removed — unit sales now reflect actual DNA targets only.

#### 2. Sales Chain — Budget-Aware Loop
Replaced the fixed `for _ in range(units_needed)` loop with a running budget tracker:
```python
hw_budget = int(q_turnover * (1 - MAINTENANCE_PCT))  # 78% of turnover
tolerance = 0.10
hw_invoiced = 0
while active_customers:
    if hw_invoiced >= hw_budget * (1 - tolerance): break
    if hw_invoiced > hw_budget * (1 + tolerance): break
    # add chain, hw_invoiced += unit_price
```
Stops when quarterly hardware revenue lands within ±10% of the DNA target. Result: **~161 sequential SOs** across 18 quarters = EUR 16.1M ✅ (matches DNA ~EUR 16M hw revenue).

#### 3. Supplier Chains — Next-Quarter Projection with ±15% Variance
Replaced `TARGETS`-based loop with forward-looking procurement budget:
```python
bom_budget = int(next_hw_budget * COGS_PCT * (1 + variance))  # COGS_PCT=0.20, variance=±15%
pallet_cost = bom_budget // len(active_suppliers)  # equal share per supplier
```
- Looks at **next quarter's projected hw turnover** (procurement happens ahead of sales)
- Applies **±15%** random variance to simulate planning imprecision
- Each supplier gets one "pallet" delivery per procurement cycle at equal share of budget
- `pallet_cost` injected into chain metadata and picked up by template injector

#### 4. Pallet Cost in Template Injector
Supplier PO/Receipt/Invoice prompts now use `pallet_cost` from the chain item:
```python
_unit_price_val = _chain_item_pre.get('pallet_cost') or PRODUCT_BOM fallback
```

#### 5. DNA Brand Reference Cleaned
Removed `"GPUs (NVIDIA RTX 5090)"` from Pixelation Corp. supplier entry in both `di_bv_master_dna.json` and `generate_master_dna.py`. Replaced with `"GPUs (High-Performance AI Accelerators)"`.

#### 6. `document_file_clean.py` — BOM Key Added
Added `bill_of_materials` to the body harvester chain (38 BOM docs were using this key and producing empty bodies). Added string coercion guard for non-string body values.

### Expected Financial Profile for Run 2
| Stream | Expected | Basis |
|--------|----------|-------|
| Outbound Revenue | ~EUR 16.1M | 161 sales × ~EUR 100K avg |
| COGS | ~EUR 3.4M | 20% of hw revenue ±15% variance |
| Gross Margin | ~79% | Software/hardware KMS product mix |
| Maintenance Revenue | ~EUR 3.1M | 2,918 invoices × EUR 1,250/qtr |
| Maintenance % of Revenue | ~16% | Growing with installed base |

### Run 2 Configuration
- **Semaphore**: 10 (reduced from 15 for lower ghost rate)
- **Region**: europe-west1 (Belgium)
- **Model**: gemini-2.5-flash-lite
- **Input**: 32,906 prompts (`prompts_30k.jsonl`)
- **Output**: `docs_master.jsonl`
- **ETA**: ~3.75 hours

#### 7. Pre-Filled Template Architecture for Sequential Financial Documents

A critical architectural decision: all **SEQUENTIAL FLOW financial documents are pre-filled templates**, not free-form LLM generation. The prompt instructs the model to return the document **exactly as provided**, within the required JSON schema. The LLM's role is purely schema compliance, not content invention.

This applies to the following doc types:

**Customer chain (outbound):**
| Doc Type | Content Pre-Filled |
|----------|--------------------|
| `Sales Order` | Order #, buyer, product, qty, unit price (ERA-aware: Proxima/Trinity), line total, BTW, total due |
| `Delivery Note` | DN #, buyer, product, qty, delivery date, chain day |
| `Invoice` | Invoice #, buyer, product, unit price, BTW (21%), total due, payment terms |
| `Maintenance Contract Invoice` | Invoice #, client, service period, quarterly rate (€1,250), BTW, total due |

**Supplier chain (inbound):**
| Doc Type | Content Pre-Filled |
|----------|--------------------|
| `Purchase Order` | PO #, supplier, components, pallet cost (budget-derived), quarter |
| `Logistics Component Receipt` | Receipt #, supplier, components received, pallet cost, chain day |
| `Supplier Invoice (Inbound)` | Invoice #, supplier, components, pallet cost, BTW, total due |

**Contract partner chain (inbound):**
| Doc Type | Content Pre-Filled |
|----------|--------------------|
| `Contract Partner Invoice (Inbound)` | Invoice #, contractor (Aura-Global/Logi-Flow), service, quarterly rate, BTW |

**Why pre-filled templates?**
- Guarantees financial consistency across the entire chain (SO amount = DN amount = Invoice amount)
- Prevents LLM from inventing arbitrary figures
- Ensures chain traceability (same order # flows through SO → DN → Invoice)
- Makes the corpus suitable for financial reasoning evaluation — numbers are ground truth

BAU documents of the same type (e.g. `BAU: Sales Order`) are free-form narrative — discussions about sales pipeline, forecasts, performance reviews — and do NOT use pre-filled templates.

### REMAINING PIPELINE (After Run 2 completes)
1. ✅ `generate_document_prompts.py` — **COMPLETE**
2. 🔄 `generate_full_documents.py` — **RUNNING**
3. ⏳ `ghost_harvest.py` (if ghosts > 0) — **STANDBY**
4. ⏳ `document_file_clean.py` — **READY** (BOM key fix applied)
5. ⏳ Financial audit (sequential only) — verify EUR 16M revenue, 20% COGS
6. ⏳ Re-ingest into Lorenz KMS — **PENDING**

---

## SESSION 6 — CORPUS INTEGRITY AUDIT & GENERATOR REFACTOR

**Date**: 2026-04-10 ~11:00 UTC+2

### Problems Discovered During Ingest Monitoring

#### 1. BAU Documents Generating Invoice Templates (Critical Bug)
While monitoring the ingest pipeline, BAU documents of type `Invoice`, `Sales Order`, `Delivery Note` etc. were found to contain full structured invoice templates (with BTW, IBAN, line items) — identical in format to their SEQ_ counterparts. The only distinguishing marker was `FOCUS: BAU: Invoice` at the end.

**Root cause:** The standard BAU random selection (`eligible_bau`) was drawing from `BAU_MAP` which included all FLOW doc types. When the random draw landed on `Invoice` or `Sales Order`, the template injector kicked in and pre-filled the full structured template — indistinguishable from a SEQ_ document.

**Impact:** BAU invoices were:
- Facsimiles of sequential transaction docs — no narrative value
- Using customer ID (`C_0312`) as invoice number — not unique across quarters
- Wasting LLM tagging time on structured documents that should bypass the tagger

#### 2. No Unique Document IDs on Chain Documents
All three documents in a sales chain (SO → DN → INV) used `client['id']` (the customer ID) as the document reference number. Since a customer could theoretically appear in multiple quarters, this was not a unique identifier.

---

### Fixes Implemented

#### Fix 1: FLOW types excluded from BAU selection
Added `FLOW_TYPES` set derived from `FLOWS` dict:
```python
FLOW_TYPES = {doc_type for flow in FLOWS.values() for doc_type in flow}
```
Both BAU fallback paths now exclude all FLOW types:
```python
eligible_bau = [b for b in BAU_MAP if b.get('target') in [role_type, "INTERNAL"] and b['type'] not in FLOW_TYPES]
```
**Result:** BAU selection is now restricted to genuinely narrative doc types only:
- CUSTOMER: `Technical Maintenance Log`, `Contract / T&C Draft`
- INTERNAL: `Bill of Materials (BOM)`, `Sales Commission Payment`, `Board Strategy / Performance Review`
- CONTRACT: `Marketing Performance Review`, `Logistics Audit / SLA Check`, `Contract Termination Notice / Legal Review`

#### Fix 2: Rolling chain counters — unique SEQ_ doc IDs
Four module-level counters introduced (persist across all quarters):
```python
_sales_chain_counter = 0       # Sales chains (SO → DN → INV)
_supplier_chain_counter = 0    # Supplier chains (PO → LCR → SINV)
_contract_chain_counter = 0    # Contract partner invoices
_maint_chain_counter = 0       # Maintenance contract invoices
```
Each chain increments its counter once and stamps all documents in the chain with the same ID:
```
SEQ_C_0312_0001  →  Sales Order, Delivery Note, Invoice (same chain)
SEQ_SUP_003_0001 →  Purchase Order, Logistics Receipt, Supplier Invoice
SEQ_CON_001_0001 →  Contract Partner Invoice (Aura-Global)
SEQ_LC_0088_0001 →  Maintenance Contract Invoice
```
**Result:** Every document has a unique, traceable ID. Chain linkage is explicit. Multiple orders to the same customer in different quarters get different counters.

#### Fix 3: Contract Partner Invoices get SEQ_ IDs
Previously `CON_001` (raw entity ID) was used. Now `SEQ_CON_001_NNNN` — consistent with all other sequential docs and fully trackable.

---

### Repo Hygiene

- All generated artifacts now route to `/data/lorenz/RAG/cache/` via `.env`
- `company_sim/` is now a pure source repo — no generated files
- `.gitignore` updated: `*.jsonl` and `*.json` excluded, only `di_bv_master_dna.json` whitelisted
- `LOG_DIR=/data/lorenz/RAG/cache/logs/` added to `.env`
- Cache directory structure: `cache/`, `cache/silos/`, `cache/logs/`

---

### Fix 4: COGS Price Spike — CoreMem & Pixelation Corp.
Per DNA: both CoreMem Inc. (DDR5 RAM) and Pixelation Corp. (AI GPUs) are flagged as *"Primary source of 2025 price spikes."* Uplift applied to `pallet_cost` on base price (not cumulative):
- 2025-Q2: +20%
- 2025-Q3 onwards: +40%

### Pre-Generation Financial Audit (Run 3)
| Quarter | HW Sales € | Maint € | Contracts € | Total Rev € | COGS € | Margin |
|---------|-----------|---------|------------|------------|--------|--------|
| 2022-Q1 | 726,000 | 196,560 | 45,374 | 967,934 | 157,398 | 83.7% |
| 2022-Q2 | 726,000 | 196,560 | 45,374 | 967,934 | 179,398 | 81.5% |
| 2022-Q3 | 726,000 | 196,560 | 45,374 | 967,934 | 169,609 | 82.5% |
| 2022-Q4 | 871,200 | 196,560 | 45,374 | 1,113,134 | 179,498 | 83.9% |
| 2023-Q1 | 871,200 | 201,096 | 45,374 | 1,117,670 | 211,656 | 81.1% |
| 2023-Q2 | 1,016,400 | 205,632 | 45,374 | 1,267,406 | 257,826 | 79.7% |
| 2023-Q3 | 1,161,600 | 211,680 | 45,374 | 1,418,654 | 326,708 | 77.0% |
| 2023-Q4 | 1,161,600 | 217,728 | 45,374 | 1,424,702 | 408,092 | 71.4% |
| 2024-Q1 | 1,306,800 | 225,288 | 45,374 | 1,577,462 | 362,585 | 77.0% |
| 2024-Q2 | 1,306,800 | 234,360 | 45,374 | 1,586,534 | 276,804 | 82.6% |
| 2024-Q3 | 1,306,800 | 244,944 | 45,374 | 1,597,118 | 334,074 | 79.1% |
| 2024-Q4 | 1,452,000 | 257,040 | 45,374 | 1,754,414 | 299,148 | 82.9% |
| 2025-Q1 | 435,600 | 270,648 | 45,374 | 751,622 | 239,932 | 68.1% |
| 2025-Q2 | 399,300 | 282,744 | 45,374 | 727,418 | 196,462 | 73.0% |
| 2025-Q3 | 363,000 | 296,352 | 45,374 | 704,726 | 263,818 | 62.6% |
| 2025-Q4 | 471,900 | 311,472 | 45,374 | 828,746 | 346,114 | 58.2% |
| 2026-Q1 | 508,200 | 328,104 | 45,374 | 881,678 | 324,340 | 63.2% |
| 2026-Q2 | 508,200 | 338,688 | 22,687 | 869,575 | 0 | 100.0% |
| **TOTAL** | **15,318,600** | **4,412,016** | **794,045** | **20,524,661** | **4,533,462** | **77.9%** |

Maintenance at 21.5% of total revenue — matches DNA 22% target ✅

### REMAINING PIPELINE (Run 3)
1. ✅ `generate_document_prompts.py` — **COMPLETE** (Run 3)
2. 🔄 `generate_full_documents.py` — **RUNNING**
3. ⏳ `ghost_harvest.py` (if needed)
4. ⏳ `document_file_clean.py` — outputs to `/data/lorenz/RAG/cache/`
5. ⏳ Re-ingest into Lorenz KMS
