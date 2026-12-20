
import re


def has_explicit_no_return_claim(documentation):
    if not documentation:
        return False

    # Normalize Markdown bullet points and numbered lists.
    lines = documentation.lower().splitlines()

    normalized_lines = []

    for line in lines:
        line = re.sub(
            r"^\s*(?:[-*+]\s+|\d+[.)]\s+)",
            "",
            line
        )
        normalized_lines.append(line.strip())

    text = "\n".join(normalized_lines)

    patterns = [
        r"\breturns?\s*:\s*(?:nothing|none|no value)\b",
        r"\bdoes not return (?:anything|a value)\b",
        r"\breturns? nothing\b",
        r"^\s*(?:nothing|none|no value)\s*[.!]?\s*$"
    ]

    return any(
        re.search(pattern, text, re.MULTILINE)
        for pattern in patterns
    )


def get_source_callables(source_analysis):
    callables = {}

    # Collect top-level functions.
    for function in source_analysis.get("functions", []):
        callables[function["name"]] = {
            **function,
            "class_name": None
        }

    # Collect class methods.
    for class_info in source_analysis.get("classes", []):
        class_name = class_info["name"]

        for method in class_info.get("methods", []):
            if method["name"] == "__init__":
                continue

            callables[method["name"]] = {
                **method,
                "class_name": class_name
            }

    return callables


def get_documented_parameters(documented):
    return {
        parameter["name"]
        for parameter in documented["parameters"]
    }


def get_source_parameters(source):
    parameters = source.get("parameters", [])

    # Remove the implicit first parameter of instance/class methods.
    if source.get("class_name") and parameters:
        if parameters[0]["name"] in ("self", "cls"):
            parameters = parameters[1:]

    return {
        parameter["name"]
        for parameter in parameters
    }


def compare_functions(source_analysis, documentation_analysis):
    findings = []

    source_callables = get_source_callables(source_analysis)

    documented_functions = {
        function["name"]: function
        for function in documentation_analysis.get("functions", [])
    }

    # Check documentation references.
    for name, documented in documented_functions.items():
        if name not in source_callables:
            findings.append({
                "category": "outdated_reference",
                "severity": "error",
                "function": name,
                "message": (
                    f"Documentation references '{name}', "
                    "but it was not found in the source code."
                ),
                "documentation_line": documented["line"]
            })

    # Compare documented functions and methods against source.
    for name, source in source_callables.items():

        if name not in documented_functions:
            findings.append({
                "category": "missing_documentation",
                "severity": "warning",
                "function": name,
                "class": source.get("class_name"),
                "message": (
                    f"'{name}' exists in the source code "
                    "but has no documentation section."
                ),
                "source_line": source["line"]
            })
            continue

        documented = documented_functions[name]

        source_parameters = get_source_parameters(source)
        documented_parameters = get_documented_parameters(documented)

        # Documented parameters absent from source.
        for parameter in documented_parameters - source_parameters:
            findings.append({
                "category": "incorrect_parameter",
                "severity": "error",
                "function": name,
                "parameter": parameter,
                "message": (
                    f"Parameter '{parameter}' is documented "
                    f"for '{name}' but does not exist in the source code."
                ),
                "documentation_line": documented["line"],
                "source_line": source["line"]
            })

        # Source parameters missing from documentation.
        for parameter in source_parameters - documented_parameters:
            findings.append({
                "category": "missing_parameter_documentation",
                "severity": "warning",
                "function": name,
                "parameter": parameter,
                "message": (
                    f"Parameter '{parameter}' exists in '{name}' "
                    "but is not documented."
                ),
                "documentation_line": documented["line"],
                "source_line": source["line"]
            })

        # Validate explicit return claims.
        source_returns_value = bool(source.get("returns", []))

        documented_returns = documented.get("returns")

        claims_no_return = has_explicit_no_return_claim(
            documented_returns
        )

        claims_return_value = bool(documented_returns)

        if claims_no_return and source_returns_value:
            findings.append({
                "category": "incorrect_return_documentation",
                "severity": "error",
                "function": name,
                "message": (
                    f"Documentation claims '{name}' returns nothing, "
                    "but the source contains value-returning expressions."
                ),
                "source_line": source["line"],
                "documentation_line": documented["line"]
            })

        elif claims_return_value and not source_returns_value:
            findings.append({
                "category": "incorrect_return_documentation",
                "severity": "error",
                "function": name,
                "message": (
                    f"Documentation describes a return value for "
                    f"'{name}', but no explicit value-returning "
                    "expression was found in the source."
                ),
                "source_line": source["line"],
                "documentation_line": documented["line"]
            })

    return {
        "finding_count": len(findings),
        "findings": findings
    }
