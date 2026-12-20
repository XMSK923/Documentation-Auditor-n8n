# Documentation Auditor

Documentation Auditor is an automated tool that checks whether a Python project's Markdown documentation accurately describes its source code.

It identifies missing documentation and inconsistencies, then uses AI to explain the detected issues and suggest possible corrections.

## What does it do?

The project combines Python static analysis with an n8n workflow to automate the documentation review process.

Its main capabilities include:

- **Source Code Analysis:** Examines Python files to identify functions, parameters, return information, and other code details.
- **Documentation Parsing:** Reads Markdown documentation and extracts information about documented functions and their parameters.
- **Comparison:** Checks the source code against its documentation to identify missing or incorrect information.
- **AI-Assisted Analysis:** Uses an AI model to explain detected issues and suggest corrections.
- **Report Generation:** Produces a Markdown report containing the audit results, explanations, and suggested improvements.

## How does it work?

The project has two main parts:

### 1. Python Analyzer

The Python analyzer examines the source code and documentation, compares them, and identifies potential issues.

It also provides an API that allows other applications to send code and documentation for analysis.

### 2. n8n Workflow

The n8n workflow connects the different parts of the project.

It sends the input to the Python API, processes the results, uses an AI model to explain the findings, and generates a downloadable audit report.

## Technologies Used

- **Python:** Source code analysis and API development.
- **FastAPI:** Provides an API for communicating with the analyzer.
- **n8n:** Automates the auditing workflow.
- **Groq API:** Provides AI-generated explanations and suggestions.
- **Markdown:** Used for documentation and audit reports.

## Project Structure

The project is organized into the following main components:

- `analyzer/` — Contains the source code analyzer, documentation parser, and comparison engine.
- `tests/` — Contains tests for checking the comparison engine.
- `api.py` — Provides the API used by the n8n workflow.
- `sample.py` — Example Python source code.
- `sample.md` — Example Markdown documentation.

## Documentation

Additional documentation is available in the `docs/` directory:

- `WORKFLOW.md` — Explains how the n8n workflow operates.
- `TECHNICAL_OVERVIEW.md` — Explains the Python analyzer and API.

**Setup and running instructions are provided in the final section of this README.**

## Running the Project

The complete setup and running guide will be provided here, including the required dependencies and instructions for running the Python API and n8n workflow.
