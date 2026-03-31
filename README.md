# WARNING - DO NOT USE THIS REPO UJTIL THIS WARNING HAS BEEN REMOVED, I HAVE UNCOVERED A MAJOR ISSUE WITH THE PROMPT GENERATION PROCESS
*This issue causes ever document to be tied to a 2025 base :STAKES: statement, and that kills the timeline by injecting todays issues into every prompt .... I am in the process of repairing it ... 

# The Lorenz AI Benchmark (Evaluation Set)

This repository contains the **Test Data Generation Software**, the **60,000 Prompt Atlas**, and the **Company DNA Framework** developed by me for testing the Lorenz Knowledge Management System. 

These assets serve as an independent, deterministic benchmark for evaluating AI performance and EU AI Act compliance.

## The Sovereign Narrative: Twists & Turns

The default simulation environment (**Data Intelligence B.V.**) isn't just a collection of static files; it's a "living" story of a company undergoing total technological disruption. Key narrative threads include:

*   **The Sovereign Pincer**: Caught between the **US Cloud Act** (extraterritorial data seizure) and the **EU AI Act** (strict transparency mandates), DI B.V. must build the **Trinity System**—an entirely air-gapped, owner-controlled stack—to survive.
*   **The 2025 "Margin Collapse"**: Just as the pivot to AI begins, global RAM and GPU spot prices (specifically from suppliers like **CoreMem** and **Pixelation Corp**) surge, decimating the once-profitable Proxima KMS margins and forcing a desperate search for alternatives.
*   **The R&D Cultural War**: The influx of specialized AI/ML talent to build Trinity creates a "cultural divide" with the old-guard Bayesian developers, leading to heated email chains, technical friction, and key staff departure.
*   **The "Aura Audit" Tension**: During the financial crisis, the **Board** instigates a high-stakes audit of the **Aura-Global** marketing contract, resulting in a stressed legal battle and eventual contract termination.
*   **The Shenzhen BIOS Scare**: In 2026, a confidential project to validate low-cost Chinese motherboards (**Project Shenzhen-Validation**) hits a massive roadblock when undocumented code is found in a BIOS sample, triggering a "red flag" panic across the R&D and Legal departments before being identified as a false alarm.
*   **The Technological Ghost**: Beneath the modern GraphRAG architecture of Trinity lie the "search primitives" of the legacy **Lexicore** and **Proxima** engines, providing a 15-year audit trail of technical evolution.

## Digital Twin Generation Workflow

The process is divided into three distinct phases:

1.  **Phase 1: `generate_master_dna.py`**
    - Uses a high-reasoning model (e.g., `gemini-2.5-pro`) to architect the company's "Corporate DNA".
    - **IMPORTANT**: Once the DNA is generated, you **MUST** manually review and edit it to ensure logical consistency. Even top-tier models can make errors. Review the output JSON thoroughly and correct any issues before proceeding.

2.  **Phase 2: `generate_document_prompts.py`**
    - Orchestrates 60,000 document prompts based on the Timeline and Corporate DNA using **pure Python logic** (no LLM required).
    - Logic ensures temporal consistency and narrative cohesion.

3.  **Phase 3: `generate_full_documents.py`**
    - An asynchronous generator that uses a fast, cost-effective model (e.g., `gemini-2.0-flash`) to generate the full body text for each prompt.

## Setup & Usage

### Prerequisites
- Python 3.10+
- Google Cloud Vertex AI access (configured via `gcloud`) - or your own alternative LLM - local or provider based
- `.env` file with your credentials (see `.env.example`)
 Edit DNA**: (Crucial step!)
3.  **Generate Prompts**: `python generate_document_prompts.py`
4.  **Generate Documents**: `python generate_full_documents.py`

## License & Attribution

### European Union Public Licence (EUPL 1.2)
These assets are released under the **EUPL 1.2**. This license applies strictly to the **Generation Logic** and **Test Datasets** contained herein. It does **not** grant rights to the proprietary Lorenz Knowledge Management System, its UI, its Forensic Framework or its core search primitives.

### Commercial Attribution
I have been cutting code since 1979 and I value integrity over "vibes." If you utilize this logic or these prompts to evaluate, benchmark, or validate a commercial/saleable product, a **formal mention of this project would be appreciated**. 

Let the industry know you are testing against a **Sovereign Forensic Standard**.
