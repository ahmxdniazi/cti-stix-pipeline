# Project Overview: CTI-STIX Pipeline

> Derived from the Anthropic Threat Intelligence Report (August 2025)

---

## Objective

Build an end-to-end Python pipeline that ingests a Cyber Threat Intelligence (CTI) PDF report and automatically outputs a standards-compliant **STIX 2.1 JSON bundle** — the universal format for sharing structured threat intelligence across security platforms.

The project demonstrates how AI tools can accelerate threat intelligence workflows, transforming unstructured analyst reports into machine-readable, shareable threat data.

---

## Background

The source document — Anthropic's **Threat Intelligence Report: August 2025** — documents several real-world misuse cases of AI models by threat actors. Key findings from the report inform the types of entities this pipeline targets:

| Threat Category | Example from Report |
|----------------|---------------------|
| Vibe hacking | GTG-2002 used Claude Code for automated network intrusion across 17 organizations |
| North Korean IT worker fraud | Operatives using Claude to pass technical interviews and maintain employment at Fortune 500 companies |
| No-code ransomware | UK-based actor (GTG-5004) sold AI-generated RaaS packages for $400–$1,200 on dark web forums |
| Chinese APT operations | Threat actor used Claude across 12 of 14 MITRE ATT&CK tactics in a 9-month campaign against Vietnamese infrastructure |
| AI-enhanced fraud | MCP-powered stealer log analysis, carding stores, romance scam bots |

---

## Methodology

The pipeline follows a structured 3-phase approach:

### Phase 1 — PDF Ingestion & Text Extraction
- Tool: **PyMuPDF** (`fitz`)
- Extracts raw text from all pages of a CTI PDF report
- Handles multi-page, multi-column threat intelligence documents

### Phase 2 — CTI Entity Extraction
Two extraction modes:

**Mode A — Regex/Keyword (offline, fast):**
- Regex patterns for IPv4 addresses and domain names
- Keyword matching for malware families, attack techniques, and actor labels

**Mode B — LLM-powered (GPT-4o-mini):**
- Structured prompt engineering for richer entity recognition
- Returns JSON with six entity categories: malware, attack patterns, indicators, threat actors, tools, campaigns

### Phase 3 — STIX 2.1 Bundle Construction
- Uses the `stix2` Python library
- Creates typed SDOs (STIX Domain Objects) for each entity type
- Generates SROs (STIX Relationship Objects) linking related entities
- Serializes the bundle to a portable JSON file

---

## Results

From the Anthropic August 2025 report, the pipeline extracted:

```json
{
  "malware": ["ransomware", "virus"],
  "attack_patterns": ["phishing"],
  "indicators": [],
  "threat_actors": ["apt", "group", "team"]
}
```

The resulting STIX bundle contained **7 objects**: 2 Malware SDOs, 1 AttackPattern SDO, 3 ThreatActor SDOs, and 1 Relationship SRO connecting ransomware → virus via a `uses` relationship.

The bundle was visualized using the **STIX Visualizer** (stix2viz), showing an interactive graph of entity nodes and their relationships.

---

## Conclusion

This pipeline demonstrates:

1. **Automation of CTI workflows** — manual report-to-STIX conversion takes hours; this pipeline does it in seconds.
2. **Standards compliance** — output is valid STIX 2.1, compatible with TAXII servers, OpenCTI, MISP, and other platforms.
3. **Extensibility** — the modular architecture allows swapping in better LLMs, adding more entity types, or plugging into live threat feeds.
4. **Educational value** — the project illustrates how AI is both a subject of threat intelligence (as documented in the Anthropic report) and a tool for processing it.

---

## Technologies Used

| Tool | Role |
|------|------|
| Python 3.10+ | Core language |
| PyMuPDF (fitz) | PDF text extraction |
| stix2 | STIX 2.1 object modeling |
| OpenAI GPT-4o-mini | LLM entity extraction |
| Google Colab | Cloud notebook execution environment |
| STIX Visualizer | Interactive graph visualization of bundles |

---

## References

- [STIX 2.1 Specification](https://docs.oasis-open.org/cti/stix/v2.1/)
- [MITRE ATT&CK Framework](https://attack.mitre.org/)
- [stix2 Python Library](https://stix2.readthedocs.io/)
- [Anthropic Threat Intelligence Report, August 2025](https://www.anthropic.com)
