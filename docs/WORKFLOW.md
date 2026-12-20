# Workflow Overview

The Documentation Auditor uses n8n to connect the Python analyzer with an AI model and automate the documentation review process.

The workflow receives Python source code and its Markdown documentation, sends them for analysis, processes the results, and generates a downloadable report.

## Workflow Process

The workflow consists of eight nodes:

### 1. Start Audit

**Node:** Manual Trigger

Starts the workflow when the user executes it manually in n8n.

### 2. Prepare Audit Input

**Node:** Edit Fields

Prepares the information required for the audit:

- Project name
- Python source code
- Markdown documentation

### 3. Run Python Audit

**Node:** HTTP Request

Sends the input to the Python API, which analyzes the source code and documentation and returns the comparison results.

### 4. Structure Audit Results

**Node:** Code

Organizes the API response into a consistent structure that can be used by the following nodes.

### 5. Generate AI Analysis

**Node:** HTTP Request

Sends the audit findings to the Groq API.

The AI model explains the detected issues and suggests possible corrections. It uses the analyzer's findings as its reference rather than independently changing the source code.

### 6. Parse AI Report

**Node:** Code

Processes the AI response and extracts the explanations, suggested corrections, and overall assessment.

### 7. Generate Audit Report

**Node:** Code

Combines the original audit findings with the AI-generated explanations and suggestions to create a readable Markdown report.

### 8. Prepare Report File

**Node:** Code

Converts the generated Markdown report into a downloadable file.

## Final Output

The workflow produces a Markdown audit report containing:

- Audit overview and statistics.
- Detected documentation issues.
- Explanations of the findings.
- Suggested corrections.
- An overall assessment of the documentation.

The report can be downloaded directly from the workflow execution results.

## Requirements

The workflow depends on:

- A running instance of the Python API.
- A configured Groq API credential in n8n.
- An active n8n instance.

The Python API must remain running while the workflow is being executed so that n8n can communicate with it.