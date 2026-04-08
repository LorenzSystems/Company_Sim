# Gemini Output Resilience Guide

## Overview

When using Google's Gemini models for structured JSON output, the model may return varying JSON structures depending on:
- Temperature and randomness settings
- Model version (Gemini 1.0 Pro, 1.5 Flash, 1.5 Pro, etc.)
- Context window usage and token pressure
- Specific prompt phrasing and examples provided

This document describes the resilience patterns implemented in `document_file_clean.py` to handle these variations.

## Common Output Variations

### 1. Document Content Key Names

Gemini may use different keys for the main document text content:

| Expected | Variations Seen |
|----------|-----------------|
| `file` | `text`, `content`, `body`, `document` |

**Resilience Pattern:**
```python
body_text = (
    refined_data.get("file") or
    refined_data.get("text") or
    refined_data.get("content") or
    refined_data.get("body") or
    refined_data.get("document") or
    ""
)
```

### 2. Metadata Structure

Gemini may return metadata in two ways:

**Nested (Expected):**
```json
{
  "file": "content...",
  "metadata": {
    "id": "doc_123",
    "quarter": "2024-Q1"
  }
}
```

**Flat (Alternative):**
```json
{
  "file": "content...",
  "id": "doc_123",
  "quarter": "2024-Q1"
}
```

**Resilience Pattern:**
```python
raw_meta = refined_data.get("metadata") or {}
if not raw_meta and isinstance(refined_data, dict):
    # Extract likely metadata fields from root
    possible_meta_keys = ["id", "quarter", "security_level", 
                          "interest_group", "user_id", "year"]
    raw_meta = {k: refined_data[k] for k in possible_meta_keys 
                if k in refined_data}
```

### 3. Field Name Variations

Metadata fields may use different naming conventions:

| Standard | Alternative |
|----------|-------------|
| `security_level` | `security-level` |
| `interest_group` | `interest-group` |

**Resilience Pattern:**
```python
full_metadata = {
    "security-level": int(raw_meta.get("security_level") 
                      or raw_meta.get("security-level") or 30),
    "interest-group": raw_meta.get("interest_group") 
                      or raw_meta.get("interest-group") or ["Public"],
}
```

## Contributing

When adding new resilience patterns:

1. **Document the variation** in this file
2. **Add fallback checks** in `document_file_clean.py`
3. **Comment the code** with `GEMINI RESILIENCE:` prefix
4. **Test with actual output** from different model runs

## Related Files

- `/home/company_sim/document_file_clean.py` - Main processing script
- `/home/company_sim/generate_full_documents.py` - Document generation
- `/home/lorenz/codebase/py/RAG/agentic/ingest/nemo_inflow_control.py` - Ingestion pipeline

## Version History

- **2024-04-08**: Initial resilience patterns for 33K document generation
  - Added content key fallbacks (file, text, content, body, document)
  - Added metadata flat/nested detection
  - Added field name normalization (underscore vs hyphen)
