
import argparse
import json
import sys
from pathlib import Path

from analyzer.analyzer import analyze_python
from analyzer.documentation_parser import parse_markdown
from analyzer.comparison_engine import compare_functions


def run_audit(source_path, documentation_path):
    source_path = Path(source_path)
    documentation_path = Path(documentation_path)

    source_code = source_path.read_text(encoding="utf-8")
    documentation = documentation_path.read_text(encoding="utf-8")

    source_analysis = analyze_python(source_code)
    documentation_analysis = parse_markdown(documentation)

    comparison = compare_functions(
        source_analysis,
        documentation_analysis
    )

    source_function_count = len(source_analysis["functions"])

    source_method_count = sum(
        len(class_info["methods"])
        for class_info in source_analysis["classes"]
    )

    report = {
        "project": {
            "source_file": str(source_path),
            "documentation_file": str(documentation_path)
        },
        "summary": {
            "source_functions": source_function_count,
            "source_methods": source_method_count,
            "source_classes": len(source_analysis["classes"]),
            "documented_functions": documentation_analysis["function_count"],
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

    return report


def main():
    parser = argparse.ArgumentParser(
        description="Audit Python source code against Markdown documentation."
    )

    parser.add_argument(
        "source",
        help="Path to the Python source file."
    )

    parser.add_argument(
        "documentation",
        help="Path to the Markdown documentation file."
    )

    parser.add_argument(
        "-o",
        "--output",
        help="Optional path to save the JSON audit report."
    )

    args = parser.parse_args()

    try:
        report = run_audit(args.source, args.documentation)

        report_json = json.dumps(report, indent=2)

        if args.output:
            output_path = Path(args.output)
            output_path.write_text(
                report_json,
                encoding="utf-8"
            )
            print(f"Audit report saved to: {output_path}")
        else:
            print(report_json)

    except FileNotFoundError as error:
        print(f"File not found: {error.filename}", file=sys.stderr)
        return 1

    except SyntaxError as error:
        print(f"Invalid Python syntax: {error}", file=sys.stderr)
        return 1

    except UnicodeDecodeError as error:
        print(f"Unable to decode file: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
