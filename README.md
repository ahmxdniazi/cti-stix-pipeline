<p align="center">
  <img src="assets/banner/banner.svg" alt="CTI-STIX Pipeline Banner" width="100%"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-00d4ff?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/STIX-2.1-ff4d6d?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0xMiAyTDIgN2wxMCA1IDEwLTV6TTIgMTdsMTAgNSAxMC01TTIgMTJsMTAgNSAxMC01Ii8+PC9zdmc+&logoColor=white"/>
  <img src="https://img.shields.io/badge/License-MIT-0070f3?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Status-Active-00c853?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Colab-Ready-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white"/>
</p>

<p align="center">
  <strong>Transform unstructured Cyber Threat Intelligence reports into machine-readable STIX 2.1 bundles using AI-powered entity extraction.</strong>
</p>

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Screenshots](#screenshots)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technologies](#technologies)
- [Future Improvements](#future-improvements)
- [Author](#author)
- [License](#license)

---

## Overview

**CTI-STIX Pipeline** is a Python-based automation tool that bridges the gap between raw threat intelligence documents and structured, shareable cybersecurity data.

Security analysts spend hours manually converting threat reports into STIX format for ingestion by platforms like OpenCTI, MISP, and Splunk. This pipeline automates that process in three stages:

```
PDF Report  ──►  Entity Extraction  ──►  STIX 2.1 Bundle  ──►  Visualizer
             (regex / GPT-4o-mini)      (stix2 library)       (stix2viz)
```

The project was developed using real-world threat intelligence from **Anthropic's August 2025 Threat Intelligence Report**, which documents advanced AI-assisted cyberattacks including vibe hacking, North Korean IT worker fraud, and AI-generated ransomware-as-a-service.

---

## Features

| Feature | Description |
|---------|-------------|
| 📄 **PDF Ingestion** | Extracts full text from multi-page CTI reports via PyMuPDF |
| 🔍 **Dual Extraction Modes** | Regex/keyword (fast, offline) OR LLM-powered (GPT-4o-mini, richer) |
| 🛡️ **STIX 2.1 Compliant** | Generates Malware, AttackPattern, Indicator, ThreatActor SDOs + Relationships |
| 📦 **Bundle Export** | Serializes to portable `stix_bundle.json` for any TAXII-compatible platform |
| 📊 **Graph Visualization** | Compatible with STIX Visualizer for interactive entity-relationship graphs |
| 🌐 **Colab-Ready** | Full notebook included for zero-setup cloud execution |
| 🧩 **Modular Architecture** | Each stage is an independent, importable Python module |

---

## Screenshots

### 🔧 Step 1 — Install Libraries in Google Colab
<p align="center">
  <img src="assets/images/step1_install_libraries.jpg" alt="Install pdfplumber, pymupdf, stix2" width="700"/>
  <br/><em>Installing <code>pdfplumber</code>, <code>pymupdf</code>, and <code>stix2</code> in Colab</em>
</p>

---

### 📄 Step 2 — Upload PDF & Extract Text
<p align="center">
  <img src="assets/images/pdf_upload_extraction.jpg" alt="PDF upload and text extraction" width="700"/>
  <br/><em>Uploading the Anthropic Threat Intelligence Report PDF and extracting raw text</em>
</p>

---

### 🤖 Step 3 — LLM Entity Extraction
<p align="center">
  <img src="assets/images/step2_llm_extraction.jpg" alt="LLM CTI entity extraction prompt" width="700"/>
  <br/><em>GPT-4o-mini extracts structured CTI entities from the report text</em>
</p>

---

### 🔬 Step 4 — Entity Extraction Output
<p align="center">
  <img src="assets/images/entity_extraction_output.jpg" alt="Extracted entities output" width="700"/>
  <br/><em>Regex extraction identifies malware families, attack patterns, and threat actors</em>
</p>

---

### 🧱 Step 5 — STIX Object Creation
<p align="center">
  <img src="assets/images/stix_object_creation.jpg" alt="STIX 2.1 object creation code" width="700"/>
  <br/><em>Converting entities into typed STIX 2.1 SDOs using the <code>stix2</code> library</em>
</p>

---

### 📦 Step 6 — Build & Download Bundle
<p align="center">
  <img src="assets/images/step4_stix_bundle.jpg" alt="STIX bundle creation and download" width="700"/>
  <br/><em>Creating the STIX Bundle and downloading the JSON output</em>
</p>

<p align="center">
  <img src="assets/images/stix_creation_download.jpg" alt="Bundle download confirmation" width="700"/>
  <br/><em>STIX bundle saved and ready for download from Colab</em>
</p>

---

### 📊 Step 7 — Visualize the STIX Graph
<p align="center">
  <img src="assets/images/stix_visualizer.jpg" alt="STIX Visualizer graph" width="100%"/>
  <br/><em>Interactive STIX graph showing Malware, ThreatActor, and AttackPattern nodes with <code>uses</code> relationships</em>
</p>

---

### 🌐 Full Colab Notebook Interface
<p align="center">
  <img src="assets/images/google_colab_interface.jpg" alt="Google Colab full interface" width="100%"/>
  <br/><em>Complete CTI-STIX pipeline running end-to-end in Google Colab</em>
</p>

---

## Installation

### Option A — Local Python Environment

```bash
# 1. Clone the repository
git clone https://github.com/muhammadahmad/cti-stix-pipeline.git
cd cti-stix-pipeline

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install all dependencies
pip install -r requirements.txt
```

### Option B — Google Colab (Recommended for quick start)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/muhammadahmad/cti-stix-pipeline/blob/main/notebooks/cti_stix_pipeline.ipynb)

Open the notebook and run all cells — no local setup required.

---

## Usage

### CLI — Quick Run (Regex Mode)

```bash
cd src
python pipeline.py --pdf /path/to/threat_report.pdf --output stix_bundle.json
```

### CLI — LLM Mode (Richer Extraction)

```bash
# Set your API key
export OPENAI_API_KEY="sk-your-key-here"

python pipeline.py \
  --pdf /path/to/threat_report.pdf \
  --output stix_bundle.json \
  --llm
```

### Module Usage

```python
from src.pdf_extractor import extract_text_from_pdf
from src.entity_extractor import extract_entities
from src.stix_builder import create_stix_bundle, save_bundle

# Stage 1: Extract text
cti_text = extract_text_from_pdf("threat_report.pdf")

# Stage 2: Extract entities
entities = extract_entities(cti_text)
# {'malware': ['ransomware', 'virus'], 'attack_patterns': ['phishing'], ...}

# Stage 3: Build and save STIX bundle
bundle = create_stix_bundle(entities)
save_bundle(bundle, "stix_bundle.json")
```

### LLM Extraction Module

```python
from src.llm_extractor import extract_entities_with_llm

entities = extract_entities_with_llm(
    text=cti_text,
    api_key="sk-...",        # or set OPENAI_API_KEY env var
    model="gpt-4o-mini",
)
print(entities["threat_actors"])
# ['APT41', 'Lazarus Group', ...]
```

### Visualize the Output

1. Go to [STIX Visualizer](https://oasis-open.github.io/cti-stix-visualization/)
2. Upload your `stix_bundle.json`
3. Explore the interactive entity relationship graph

---

## Project Structure

```
cti-stix-pipeline/
│
├── 📁 src/                          # Core Python modules
│   ├── pdf_extractor.py             # Stage 1: PDF → raw text
│   ├── entity_extractor.py          # Stage 2a: regex/keyword extraction
│   ├── llm_extractor.py             # Stage 2b: LLM-powered extraction
│   ├── stix_builder.py              # Stage 3: entities → STIX 2.1 bundle
│   └── pipeline.py                  # End-to-end CLI runner
│
├── 📁 notebooks/
│   └── cti_stix_pipeline.ipynb      # Google Colab notebook (all stages)
│
├── 📁 docs/
│   └── project_overview.md          # Full project documentation
│
├── 📁 assets/
│   ├── banner/
│   │   └── banner.svg               # Repository banner
│   ├── images/                      # Pipeline screenshots
│   │   ├── stix_visualizer.jpg
│   │   ├── entity_extraction_output.jpg
│   │   ├── stix_object_creation.jpg
│   │   └── ...
│   └── stix_bundle_sample.json      # Example STIX 2.1 output
│
├── requirements.txt                 # Python dependencies
├── .gitignore                       # Git ignore rules
├── LICENSE                          # MIT License
├── CONTRIBUTING.md                  # Contribution guidelines
└── README.md                        # This file
```

---

## Technologies

<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/PyMuPDF-00d4ff?style=flat-square"/>
  <img src="https://img.shields.io/badge/stix2-ff4d6d?style=flat-square"/>
  <img src="https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white"/>
  <img src="https://img.shields.io/badge/Google%20Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=white"/>
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white"/>
</p>

| Library | Version | Purpose |
|---------|---------|---------|
| `PyMuPDF` (fitz) | ≥ 1.23.0 | Fast, accurate PDF text extraction |
| `pdfplumber` | ≥ 0.10.0 | Alternative PDF extractor |
| `stix2` | ≥ 3.0.2 | STIX 2.1 object modeling and serialization |
| `openai` | ≥ 1.30.0 | GPT-4o-mini LLM entity extraction |
| `python-dotenv` | ≥ 1.0.0 | Secure API key management |

---

## Future Improvements

- [ ] **Named Entity Recognition (NER)** — integrate spaCy with a cybersecurity NER model for more precise entity extraction without LLM costs
- [ ] **CVE Extraction** — regex patterns for CVE IDs and mapping to STIX Vulnerability objects
- [ ] **Hash Indicators** — MD5, SHA-1, SHA-256 pattern matching and STIX Indicator SDOs
- [ ] **TAXII Integration** — push generated bundles directly to a TAXII 2.1 server
- [ ] **OpenCTI Export** — native connector for the OpenCTI threat intelligence platform
- [ ] **Relationship Inference** — LLM-driven SRO generation beyond the first-two-objects heuristic
- [ ] **Web UI** — Streamlit dashboard for drag-and-drop PDF processing with real-time visualization
- [ ] **Batch Processing** — folder-watch mode for automated processing of new reports
- [ ] **Test Suite** — pytest unit tests with STIX validation

---

## Author

<table>
  <tr>
    <td align="center">
      <strong>Muhammad Ahmad</strong><br/>
      Roll # 25I-7705<br/>
      FAST-NUCES<br/>
      <a href="https://github.com/muhammadahmad">GitHub</a>
    </td>
  </tr>
</table>

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <sub>Built with ⚡ and <code>stix2</code> · Threat intelligence, structured.</sub>
</p>
