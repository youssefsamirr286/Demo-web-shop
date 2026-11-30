"""
Main test runner for Demo Web Shop Selenium Tests
- Catalog Search & Filtering: Tests 2.1 – 2.5 (TC-06 – TC-10)
- Shopping Cart: Tests 4.1 – 4.5 (TC-16 – TC-20)
- Checkout & Payment: Tests 5.1 – 5.3, 5.5 (TC-21 – TC-23, TC-25)
Website: https://demowebshop.tricentis.com/

Run this script directly (`python main.py`) to execute all test files
sequentially using the shared Chrome WebDriver session defined in conftest.py.
"""

import sys
import pytest


TEST_FILES = [
    "test_2_1_search_valid_keyword.py",
    "test_2_2_advanced_search_price_range.py",
    "test_2_3_sort_by_price.py",
    "test_2_4_search_nonexistent_keyword.py",
    "test_2_5_empty_search_query.py",
    "test_scenario4_cart.py",
    "test_5_1_billing_and_shipping_address.py",
    "test_5_2_cash_on_delivery_payment.py",
    "test_5_3_select_shipping_method.py",
    "test_5_5_invalid_credit_card.py",
]


def main() -> int:
    """Execute all Selenium test cases via pytest."""
    return pytest.main([*TEST_FILES, "-v", "--tb=short"])


if __name__ == "__main__":
    sys.exit(main())
