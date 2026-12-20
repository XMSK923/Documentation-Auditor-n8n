

import json
import re
import sys


def extract_parameters(content):
    parameters = []
    in_parameters = False

    for line in content.splitlines():
        stripped = line.strip()

        if stripped.lower().rstrip(":") in (
            "parameters",
            "params",
            "arguments",
            "args"
        ):
            in_parameters = True
            continue

        if in_parameters:
            if not stripped:
                continue

            match = re.match(r"[-*]\s+(\w+)\s*:\s*(.+)", stripped)

            if match:
                parameters.append({
                    "name": match.group(1),
                    "description": match.group(2)
                })
            elif stripped.endswith(":"):
                in_parameters = False

    return parameters


def extract_returns(content):
    lines = content.splitlines()
    return_lines = []
    in_returns = False

    for line in lines:
        stripped = line.strip()

        if stripped.lower().rstrip(":") in (
            "returns",
            "return"
        ):
            in_returns = True
            continue

        if in_returns:
            if not stripped:
                continue

            if re.match(r"^#{1,6}\s+", stripped):
                break

            return_lines.append(stripped)

    return " ".join(return_lines) if return_lines else None


def parse_function_section(section):
    title = section["title"]

    match = re.match(r"^([a-zA-Z_]\w*)\s*\(", title)

    if not match:
        return None

    content = section["content"]
    lines = content.splitlines()

    description_lines = []

    for line in lines:
        stripped = line.strip()

        if stripped.lower().rstrip(":") in (
            "parameters",
            "params",
            "arguments",
            "args",
            "returns",
            "return"
        ):
            break

        if stripped:
            description_lines.append(stripped)

    return {
        "name": match.group(1),
        "description": " ".join(description_lines) or None,
        "parameters": extract_parameters(content),
        "returns": extract_returns(content),
        "line": section["line"]
    }


def parse_markdown(documentation):
    lines = documentation.splitlines()

    sections = []
    current_section = None

    for line_number, line in enumerate(lines, start=1):
        heading_match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)

        if heading_match:
            if current_section is not None:
                current_section["content"] = "\n".join(
                    current_section["content"]
                ).strip()

                sections.append(current_section)

            current_section = {
                "level": len(heading_match.group(1)),
                "title": heading_match.group(2),
                "line": line_number,
                "content": []
            }

        elif current_section is not None:
            current_section["content"].append(line)

    if current_section is not None:
        current_section["content"] = "\n".join(
            current_section["content"]
        ).strip()

        sections.append(current_section)

    functions = []

    for section in sections:
        function = parse_function_section(section)

        if function is not None:
            functions.append(function)

    return {
        "sections": sections,
        "functions": functions,
        "section_count": len(sections),
        "function_count": len(functions)
    }


if __name__ == "__main__":
    documentation = sys.stdin.read()

    result = parse_markdown(documentation)

    print(json.dumps(result, indent=2))
