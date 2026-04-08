# The Lorenz AI Benchmark (Evaluation Set)

# WARNING !!! DO NOT USE THIS DATASET UNTIL THIS MESSAGE IS REMOVED - I HAVE IDENTIFIED SIGNIFICANT ISSUES IN THE CREATION OF INVOICES AND INVOICE RELATED DOCUMENTS WHICH I AM NOW ADDRESSING


This repository contains the **Test Data Generation Software**, the **30,000 Document Prompt Set**, and the **Company DNA Framework** developed by me for testing the Lorenz Knowledge Management System. 

These assets serve as an independent, deterministic benchmark for evaluating AI performance and EU AI Act compliance.

## The Narrative: Twists & Turns

The default simulation environment (**Data Intelligence B.V.**) isn't just a collection of static files; it's a "living" story of a company undergoing total technological disruption. Key narrative threads include:

*   **The Data Soverignty Conflict**: Caught between the **US Cloud Act** (extraterritorial data seizure) and the **EU AI Act** (strict transparency mandates), DI B.V. must build the **Trinity System**—an entirely air-gapped, owner-controlled stack—to survive.
*   **The 2025 "Margin Collapse"**: Just as the pivot to AI begins, global RAM and GPU spot prices (specifically from suppliers like **CoreMem** and **Pixelation Corp**) surge, decimating the once-profitable Proxima KMS margins and forcing a desperate search for alternatives.
*   **The R&D Cultural War**: The influx of specialized AI/ML talent to build Trinity creates a "cultural divide" with the old-guard Bayesian developers, leading to heated email chains, technical friction, and key staff departure.
*   **The "Aura Audit" Tension**: During the financial crisis, the **Board** instigates a high-stakes audit of the **Aura-Global** marketing contract, resulting in a stressed legal battle and eventual contract termination.
*   **The Shenzhen BIOS Scare**: In 2026, a confidential project to validate low-cost Chinese motherboards (**Project Shenzhen-Validation**) hits a massive roadblock when undocumented code is found in a BIOS sample, triggering a "red flag" panic across the R&D and Legal departments before being identified as a false alarm.
*   **The Technological Ghost**: Beneath the modern GraphRAG architecture of Trinity lie the "search primitives" of the legacy **Lexicore** and **Proxima** engines, providing a 15-year audit trail of technical evolution.

## The Generation Workflow

The process is divided into five distinct phases:
## Setup & Usage

0.  **Phase 0: Environment Setup** 
    - Copy `.env.example` to `.env` and configure your Cloud Provider variables and model assignments.
    - `cp .env.example .env`

1.  **Phase 1: `generate_master_dna.py`**
    - Uses a high-reasoning model (e.g., `gemini-2.5-pro`) to architect the company's "Corporate DNA".
    - Audit and modify `di_bv_master_dna.json` to define your characters, projects, and corporate narrative.
    - You may need to tailor the code to match the way you connect to your cloud provider. I would be very happy if you would consider submitting a pull request with your changes, in the form of a new file, with different name, and a clear explanation of the changes made.
    - **IMPORTANT**: Once the DNA is generated, you **MUST** manually review and edit it to ensure logical consistency. Even top-tier models can make errors. Review the output JSON thoroughly and correct any issues before proceeding. I have found it necessary to add tweaks and even significant changes, in order to tighten different aspects of the corporate DNA.

2.  **Phase 2: `generate_document_prompts.py`**
    - Audit this file carefully to ensure logical consistency. There may be a need to carefully set up mappings if you are going to create your own specific dataset.
    - As it is, the system orchestrates 30,000 document prompts based on the Timeline and Corporate DNA using **pure Python logic** (no LLM required). The number generated can be set in an env variable.
    - Logic ensures temporal consistency and narrative cohesion.

3.  **Phase 3: `generate_full_documents.py`**
    - An asynchronous generator that uses a fast, cost-effective model (e.g., `gemini-2.5-flash-lite`) to generate the full body text for each prompt.
    - Also creates a file of "entities" which were used to create the documents. This is useful for creating entity tables in sql, and as a reminder sheet when testing the dataset.
    - As with the `generate_master_dna.py`, you may need to tailor the code to match the way you connect to your cloud provider. I would be very happy if you would consider submitting a pull request with your changes, in the form of a new file, with different name, and a clear explanation of the changes made.

4.  **Phase 4: `document_file_clean.py`**
    - strips the prompt data, tidies up the document for submission to the RAG system, and creates silo files for certain classes of document.

5.  **Phase 5: `ghost_harvest.py`**
    - Use the index reference in the "GHOSTS" file to create a small queue of the failed document prompts to be re-submitted to the generator. Using the new file, then process that file beginning at Phase 3 **(Don't forget to change the file names in .env before running the script)**


## License & Attribution

### European Union Public Licence (EUPL 1.2)
These assets are released under the **EUPL 1.2**. This license applies strictly to the **Generation Logic** and **Test Datasets** contained herein. It does **not** grant rights to the proprietary Lorenz Knowledge Management System, its UI, its Forensic Framework or its core primitives.

### Commercial Attribution
I have been cutting code since 1979 and I value integrity over "vibes." If you utilize this logic or these prompts to evaluate, benchmark, or validate a commercial/saleable product, a **formal mention of this project would be appreciated**. 

## Finally
I am seeking a sponsor/partner/investor to help me bring the Lorenz Knowledge Management System to a wider audience. I am open to any form of discussion. If you are interested, please contact me bt telephone or whatsapp on +31 6 2158 4454 or by email at kevin@sound-and-spirit.nl 


