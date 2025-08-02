# AI Test Case Generator (BDD + Pytest)

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![CI](https://img.shields.io/badge/ci-pytest-brightgreen)]()
[![License](https://img.shields.io/badge/license-MIT-lightgrey)]()

A simple yet extensible **AI-powered test case generator** that produces:
- **`pytest` test code** from function descriptions or signatures,
- **BDD-style Gherkin scenarios**,
- with OpenAI as the primary backend and optional fallback to open-source Hugging Face models.

Perfect for prototyping, QA automation, and augmenting test design with AI-assisted scenario generation.

## Features

- Generate pytest tests via AI prompts.
- Generate Gherkin BDD scenarios for behavior-driven design.
- Fallback to open-source models (e.g., Falcon) if OpenAI is unavailable.
- CLI interface (`main.py`) to drive generation.
- Easy integration with CI (example GitHub Actions provided).
- Secure config handling using `.env`.

## Quickstart

### 1. Clone and enter project
```bash
git clone https://github.com/your-username/ai-testcase-generator.git
cd ai-testcase-generator