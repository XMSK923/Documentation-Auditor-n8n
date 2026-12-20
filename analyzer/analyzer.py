
import ast
import json
import sys


def get_type_annotation(annotation):
    if annotation is None:
        return None

    return ast.unparse(annotation)


def classify_return_expression(expression):
    if isinstance(expression, ast.Constant):
        return "literal"

    if isinstance(expression, ast.Name):
        return "variable"

    if isinstance(expression, ast.Call):
        return "function_call"

    if isinstance(expression, ast.BinOp):
        return "operation"

    if isinstance(expression, ast.Compare):
        return "comparison"

    if isinstance(expression, ast.IfExp):
        return "conditional_expression"

    return "other"


class ReturnVisitor(ast.NodeVisitor):
    def __init__(self):
        self.returns = []

    def visit_Return(self, node):
        if node.value is not None:
            expression = ast.unparse(node.value)

            self.returns.append({
                "expression": expression,
                "line": node.lineno,
                "kind": classify_return_expression(node.value)
            })

    def visit_FunctionDef(self, node):
        # Do not enter nested functions.
        pass

    def visit_AsyncFunctionDef(self, node):
        # Do not enter nested functions.
        pass

    def visit_ClassDef(self, node):
        # Do not enter nested classes.
        pass

    def visit_Lambda(self, node):
        pass


def analyze_function(node):
    args = node.args

    positional_args = args.posonlyargs + args.args
    defaults = [None] * (len(positional_args) - len(args.defaults))
    defaults += args.defaults

    parameters = []

    for arg, default in zip(positional_args, defaults):
        parameters.append({
            "name": arg.arg,
            "type": get_type_annotation(arg.annotation),
            "default": ast.unparse(default) if default is not None else None,
            "required": default is None
        })

    for arg, default in zip(args.kwonlyargs, args.kw_defaults):
        parameters.append({
            "name": arg.arg,
            "type": get_type_annotation(arg.annotation),
            "default": ast.unparse(default) if default is not None else None,
            "required": default is None
        })

    if args.vararg:
        parameters.append({
            "name": args.vararg.arg,
            "type": get_type_annotation(args.vararg.annotation),
            "default": None,
            "required": False,
            "kind": "variable_positional"
        })

    if args.kwarg:
        parameters.append({
            "name": args.kwarg.arg,
            "type": get_type_annotation(args.kwarg.annotation),
            "default": None,
            "required": False,
            "kind": "variable_keyword"
        })

    visitor = ReturnVisitor()

    for statement in node.body:
        visitor.visit(statement)

    return_expressions = [
        item["expression"] for item in visitor.returns
    ]

    return {
        "name": node.name,
        "parameters": parameters,
        "returns": return_expressions,
        "return_details": visitor.returns,
        "return_type": get_type_annotation(node.returns),
        "docstring": ast.get_docstring(node),
        "line": node.lineno,
        "end_line": node.end_lineno
    }


def find_duplicates(definitions):
    duplicates = []

    for scope, entries in definitions.items():
        grouped = {}

        for entry in entries:
            name = entry["name"]
            grouped.setdefault(name, []).append(entry)

        for name, occurrences in grouped.items():
            if len(occurrences) > 1:
                duplicates.append({
                    "name": name,
                    "scope": scope,
                    "occurrences": occurrences
                })

    return duplicates


def analyze_python(source_code):
    tree = ast.parse(source_code)

    result = {
        "module_docstring": ast.get_docstring(tree),
        "functions": [],
        "classes": [],
        "imports": [],
        "duplicate_definitions": []
    }

    definitions = {
        "module": []
    }

    for node in tree.body:

        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            result["functions"].append(analyze_function(node))

            definitions["module"].append({
                "name": node.name,
                "kind": "function",
                "line": node.lineno,
                "end_line": node.end_lineno
            })

        elif isinstance(node, ast.ClassDef):
            methods = []

            class_scope = f"class:{node.name}"
            definitions.setdefault(class_scope, [])

            for child in node.body:
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    methods.append(analyze_function(child))

                    definitions[class_scope].append({
                        "name": child.name,
                        "kind": "method",
                        "line": child.lineno,
                        "end_line": child.end_lineno
                    })

            result["classes"].append({
                "name": node.name,
                "docstring": ast.get_docstring(node),
                "methods": methods,
                "line": node.lineno,
                "end_line": node.end_lineno
            })

            definitions["module"].append({
                "name": node.name,
                "kind": "class",
                "line": node.lineno,
                "end_line": node.end_lineno
            })

        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            result["imports"].append({
                "statement": ast.unparse(node),
                "line": node.lineno,
                "end_line": node.end_lineno
            })

    result["duplicate_definitions"] = find_duplicates(definitions)

    return result


if __name__ == "__main__":
    source = sys.stdin.read()

    try:
        analysis = analyze_python(source)
        print(json.dumps(analysis, indent=2))

    except SyntaxError as error:
        print(json.dumps({
            "error": "Invalid Python syntax",
            "message": str(error)
        }))
