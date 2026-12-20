
import json

from analyzer.comparison_engine import compare_functions


source_analysis = {
    "functions": [
        {
            "name": "calculate_total",
            "parameters": [],
            "returns": ["price * quantity"],
            "line": 1
        },
        {
            "name": "clear_cart",
            "parameters": [],
            "returns": [],
            "line": 5
        },
        {
            "name": "get_customer",
            "parameters": [],
            "returns": ["customer"],
            "line": 9
        }
    ]
}


documentation_analysis = {
    "functions": [
        {
            "name": "calculate_total",
            "parameters": [],
            "returns": "Nothing.",
            "line": 15
        },
        {
            "name": "clear_cart",
            "parameters": [],
            "returns": "The updated cart.",
            "line": 20
        },
        {
            "name": "get_customer",
            "parameters": [],
            "returns": None,
            "line": 25
        }
    ]
}


result = compare_functions(
    source_analysis,
    documentation_analysis
)

print(json.dumps(result, indent=2))
