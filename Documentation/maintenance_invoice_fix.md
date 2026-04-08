# Add Maintenance Contract Invoice to Financial Doc Pipeline

Legacy maintenance contracts contribute **22% of total revenue** (from DNA `services[0].revenue_contribution_percentage`), but there is currently no billing document type for them — only a `Technical Maintenance Log` (operational record). This adds `Maintenance Contract Invoice` as a proper financial doc throughout the pipeline.

---

## Changes to `generate_document_prompts.py`

### 1. BAU_MAP — Add new doc type
```python
{"type": "Maintenance Contract Invoice", "producing": "Finance", "min_sec": 30, 
 "interest": ["Finance", "Operations"], "target": "CUSTOMER", "is_long": False},
```

### 2. FLOWS — Extend CUSTOMER chain
```python
"CUSTOMER": ["Sales Order", "Delivery Note", "Invoice", "Technical Maintenance Log", "Maintenance Contract Invoice"],
```
Logic: After the maintenance log, Finance raises the recurring contract invoice.

### 3. FINANCIAL_DOC_TYPES — Add to set
```python
"Maintenance Contract Invoice",
```

### 4. build_financial_constraints() — Add new branch
```python
elif bau_type == "Maintenance Contract Invoice":
    maint_revenue_pct = 22
    # derive implied monthly contracts from quarter turnover
    q_maint_revenue = int(q_turnover * maint_revenue_pct / 100)
    implied_contracts = max(1, q_maint_revenue // (SERVICE_CONTRACT_MONTHLY * 3))  # 3 months/quarter
    return (
        f"FINANCIAL CONSTRAINTS: Legacy Maintenance Contracts represent ~{maint_revenue_pct}% of total revenue. "
        f"Quarter target turnover ~€{q_turnover:,} → maintenance revenue ~€{q_maint_revenue:,}. "
        f"Monthly contract rate: ~€{SERVICE_CONTRACT_MONTHLY:,}/contract. "
        f"Implied active contracts this quarter: ~{implied_contracts}. "
        f"This invoice covers one customer's quarterly maintenance billing. "
        f"Do not invent product names or prices."
    )
```

---

## No other files need changing
- `document_file_clean.py` SILOS: `Maintenance Contract Invoice` will route to the existing `INVOICES_OUT.jsonl` silo (it's not a separate silo key) — this is correct behaviour since it's an outbound invoice.
- DNA does not need changing.
