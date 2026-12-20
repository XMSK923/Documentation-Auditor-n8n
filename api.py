
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator

from analyzer.analyzer import analyze_python
from analyzer.documentation_parser import parse_markdown
from analyzer.comparison_engine import compare_functions


app = FastAPI(
    title="Documentation Auditor API",
    description="Analyzes Python source code against Markdown documentation.",
    version="1.0.0"
)


class AuditRequest(BaseModel):
    projectName: str
    sourceCode: str
    documentation: str

    @field_validator("projectName", "sourceCode", "documentation")
    @classmethod
    def validate_non_empty(cls, value):
        if not value.strip():
            raise ValueError("This field cannot be empty.")

        return value


@app.get("/")
def home():
    return {
        "message": "Documentation Auditor API is running."
    }


@app.post("/audit")
def audit(request: AuditRequest):
    try:
        source_analysis = analyze_python(request.sourceCode)

        documentation_analysis = parse_markdown(
            request.documentation
        )

        comparison = compare_functions(
            source_analysis,
            documentation_analysis
        )

        return {
            "project": {
                "name": request.projectName
            },
            "summary": {
                "source_functions": len(
                    source_analysis["functions"]
                ),
                "source_classes": len(
                    source_analysis["classes"]
                ),
                "documented_functions": (
                    documentation_analysis["function_count"]
                ),
                "total_findings": comparison["finding_count"],
                "errors": sum(
                    1 for finding in comparison["findings"]
                    if finding["severity"] == "error"
                ),
                "warnings": sum(
                    1 for finding in comparison["findings"]
                    if finding["severity"] == "warning"
                )
            },
            "source_analysis": source_analysis,
            "documentation_analysis": documentation_analysis,
            "comparison": comparison
        }

    except SyntaxError as error:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid Python syntax: {error}"
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
