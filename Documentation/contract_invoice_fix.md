# Contract Partner Invoice Fix — Implementation Plan

**One-sentence summary**: Add "Contract Partner Invoice (Inbound)" document type to generate inbound invoices from Aura-Global (€15k/month, terminated Q1 2026) and Logi-Flow B.V. (variable logistics) with proper financial constraints.

## Changes Required

### 1. `generate_document_prompts.py`

| Line | Change |
|------|--------|
| 223-232 | Add `"Contract Partner Invoice (Inbound)"` to `FINANCIAL_DOC_TYPES` set |
| 319 | Add `elif` branch in `build_financial_constraints()` for contract partner invoices |
| 383-387 | Add BAU_MAP entry for `"Contract Partner Invoice (Inbound)"` (target: CONTRACT, producing: Finance) |
| 408-411 | Add to `FLOWS["CONTRACT"]` chain |

**Financial constraint logic**:
- **Aura-Global**: €15,000/month = €45,000/quarter (2022-Q1 to 2026-Q1 only, then terminated)
- **Logi-Flow B.V.**: Variable based on shipment volume (scale with quarterly turnover, ~2-3% of turnover)

### 2. `document_file_clean.py`

| Line | Change |
|------|--------|
| 28-29 | Add `SILOS["Contract Partner Invoice (Inbound)"] = SILOS["Supplier Invoice (Inbound)"]` (shared handle) |

## Verification

After changes, regenerate prompts and verify:
- Contract Partner Invoices appear in SEQ financial count
- Aura-Global invoices stop after 2026-Q1
- Logi-Flow invoice amounts scale reasonably with quarter turnover
