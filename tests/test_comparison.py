
import unittest

from analyzer.analyzer import analyze_python
from analyzer.documentation_parser import parse_markdown
from analyzer.comparison_engine import compare_functions


class TestComparisonEngine(unittest.TestCase):

    def run_comparison(self, source_code, documentation):
        source_analysis = analyze_python(source_code)
        documentation_analysis = parse_markdown(documentation)

        return compare_functions(
            source_analysis,
            documentation_analysis
        )

    def test_correct_documentation(self):
        source = """
def calculate_total(price, quantity):
    return price * quantity
"""

        documentation = """
# Shopping

## calculate_total()

Calculates the total price.

Parameters:
- price: Item price.
- quantity: Number of items.

Returns:
- The calculated total.
"""

        result = self.run_comparison(source, documentation)

        self.assertEqual(result["finding_count"], 0)

    def test_incorrect_parameter(self):
        source = """
def calculate_total(price, quantity):
    return price * quantity
"""

        documentation = """
# Shopping

## calculate_total()

Calculates the total price.

Parameters:
- price: Item price.
- quantity: Number of items.
- discount: Discount percentage.
"""

        result = self.run_comparison(source, documentation)

        self.assertTrue(
            any(
                finding["category"] == "incorrect_parameter"
                for finding in result["findings"]
            )
        )

    def test_missing_parameter_documentation(self):
        source = """
def calculate_total(price, quantity):
    return price * quantity
"""

        documentation = """
# Shopping

## calculate_total()

Calculates the total price.

Parameters:
- price: Item price.
"""

        result = self.run_comparison(source, documentation)

        self.assertTrue(
            any(
                finding["category"] == "missing_parameter_documentation"
                for finding in result["findings"]
            )
        )

    def test_incorrect_return_documentation(self):
        source = """
def clear_cart():
    return True
"""

        documentation = """
# Shopping

## clear_cart()

Clears the shopping cart.

Returns:
- Nothing.
"""

        result = self.run_comparison(source, documentation)

        self.assertTrue(
            any(
                finding["category"] == "incorrect_return_documentation"
                for finding in result["findings"]
            )
        )

    def test_outdated_function_reference(self):
        source = """
def calculate_total(price, quantity):
    return price * quantity
"""

        documentation = """
# Shopping

## calculate_discount()

Calculates the discount.
"""

        result = self.run_comparison(source, documentation)

        self.assertTrue(
            any(
                finding["category"] == "outdated_reference"
                for finding in result["findings"]
            )
        )


    def test_missing_function_documentation(self):
        source = """
def calculate_total(price, quantity):
    return price * quantity

def calculate_discount(price, discount):
    return price * discount
"""

        documentation = """
# Shopping

## calculate_total()

Calculates the total price.

Parameters:
- price: Item price.
- quantity: Number of items.
"""

        result = self.run_comparison(source, documentation)

        self.assertTrue(
            any(
                finding["category"] == "missing_documentation"
                and finding["function"] == "calculate_discount"
                for finding in result["findings"]
            )
        )


if __name__ == "__main__":
    unittest.main()
