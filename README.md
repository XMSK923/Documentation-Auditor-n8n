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

- Python: Source code analysis and API development.
- FastAPI: Provides an API for communicating with the analyzer.
- n8n: Automates the auditing workflow.
- Groq API: Provides AI-generated explanations and suggestions.
- Markdown: Used for documentation and audit reports.

## Project Structure

The project is organized into the following main components:

- `analyzer/` — Contains the source code analyzer, documentation parser, and comparison engine.
- `tests/` — Contains tests for checking the comparison engine.
- `api.py` — Provides the API used by the n8n workflow.
- `sample.py` — Example Python source code.
- `sample.md` — Example Markdown documentation.
- `Documentation Auditor.json` — Exported n8n workflow.
- `requirements.txt` — Lists the required Python packages.

## Documentation

Additional documentation is available in the `docs/` directory:

- `WORKFLOW.md` — Explains how the n8n workflow operates.
- `TECHNICAL_OVERVIEW.md` — Explains the Python analyzer and API.

## Running the Project

### Requirements

Before starting, make sure you have:

- Python installed.
- Docker Desktop installed and running.
- An n8n instance.
- A Groq API key.

### 1. Install Python Dependencies

Open a terminal in the project folder and run:

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows:**

```powershell
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### 2. Start the Python API

From the project folder, run:

```bash
python -m uvicorn api:app --host 0.0.0.0 --port 8000
```

Keep this terminal running while using the workflow.

To check that the API is working, open:

`http://localhost:8000`

You can also access the API documentation at:

`http://localhost:8000/docs`

### 3. Import the n8n Workflow

1. Open your n8n instance.
2. Import `Documentation Auditor.json`.
3. Configure the Groq API credential required by the workflow.
4. Make sure the Python API is running before executing the workflow.

If n8n is running through Docker Desktop, the workflow should use `host.docker.internal` to reach the Python API running on your computer.

### 4. Run the Workflow

1. Open the imported workflow.
2. Enter the project name, Python source code, and Markdown documentation in the input node.
3. Execute the workflow.
4. Download the generated Markdown audit report from the final node's output.