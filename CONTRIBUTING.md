# Contributing to CTI-STIX Pipeline

Thank you for your interest in contributing! This project benefits from community improvements across entity extraction accuracy, STIX modeling, and documentation.

---

## Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/cti-stix-pipeline.git
   cd cti-stix-pipeline
   ```
3. Create a **virtual environment** and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Create a **feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

---

## Types of Contributions

| Type | Examples |
|------|---------|
| 🐛 Bug fixes | Fix incorrect STIX object mapping, regex false positives |
| ✨ Features | New entity types (CVE, hashes), better LLM prompts |
| 📖 Docs | Improve README, add docstrings, tutorials |
| 🧪 Tests | Unit tests for extractors, STIX validation |
| 🎨 UX | Better CLI output, progress bars |

---

## Code Standards

- Follow **PEP 8** style guidelines.
- Add **docstrings** to all public functions (Google style).
- Keep functions focused — single responsibility.
- Run your code before submitting.

---

## Pull Request Checklist

- [ ] Code follows PEP 8 and project style.
- [ ] Docstrings added/updated.
- [ ] No secrets, API keys, or PDF files committed.
- [ ] Brief description of the change in the PR body.

---

## Reporting Issues

Open a GitHub Issue with:
- A clear title.
- Steps to reproduce.
- Expected vs actual behavior.
- Your Python version and OS.

---

## Code of Conduct

Be respectful and constructive. All contributions are welcome regardless of experience level.
