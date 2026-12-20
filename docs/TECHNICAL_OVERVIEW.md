# Technical Overview

## Introduction

The Documentation Auditor is built with Python and FastAPI. It analyzes Python source code, reads its Markdown documentation, and compares both to identify missing or incorrect documentation.

The Python analyzer performs the actual comparison, while n8n connects the API to an AI model that explains the results and suggests corrections.

## Main Components

### 1. Python Analyzer

**File:** `analyzer/analyzer.py`

Uses Python's AST (Abstract Syntax Tree) to inspect source code without executing it.

It extracts information such as:
- Functions and classes.
- Function parameters and their types.
- Default parameter values.
- Return statements.
- Imports and duplicate definitions.

### 2. Documentation Parser

**File:** `analyzer/documentation_parser.py`

Reads Markdown documentation and extracts:
- Function names.
- Descriptions.
- Documented parameters.
- Return information.
- Documentation sections and their line numbers.

### 3. Comparison Engine

**File:** `analyzer/comparison_engine.py`

Compares the information extracted from the source code and documentation.

It identifies issues such as:
- Missing function documentation.
- Incorrect or missing parameters.
- Outdated function references.
- Incorrect return documentation.

### 4. Command-Line Auditor

**File:** `analyzer/auditor.py`

Allows users to run an audit directly using Python files and Markdown documentation.

It can display the results as JSON or save them to a report file.

### 5. Python API

**File:** `api.py`

Uses FastAPI to make the analyzer accessible to n8n.

It provides two endpoints:

- `GET /` — Checks whether the API is running.
- `POST /audit` — Receives the project name, source code, and documentation, then returns the audit results.

## How the Components Work Together

1. The Python Analyzer extracts information from the source code.
2. The Documentation Parser extracts information from the Markdown file.
3. The Comparison Engine checks both results and identifies issues.
4. The API returns the findings to n8n.
5. n8n sends the findings to the Groq AI model for explanations and suggested corrections.
6. n8n combines everything into a downloadable Markdown report.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| AST | Source code analysis |
| Regular Expressions | Markdown parsing |
| FastAPI | Python API |
| Pydantic | Input validation |
| n8n | Workflow automation |
| Groq API | AI-powered explanations |

