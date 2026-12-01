"""
Main test runner for Demo Web Shop Selenium Test Suite (Tests 1.1 – 5.5 / TC-01 – TC-25)
Website: https://demowebshop.tricentis.com/

Run this script directly (`python main.py`) to execute all 25 test files
sequentially using the shared Chrome WebDriver session defined in conftest.py.
"""

import sys
import pytest


TEST_FILES = [
    # Scenario 1: User Registration & Login (TC-01 – TC-05)
    "test_1_1_register_new_user.py",
    "test_1_2_register_existing_email.py",
    "test_1_3_register_password_mismatch.py",
    "test_1_4_login_my_account.py",
    "test_1_5_login_wrong_details.py",
    # Scenario 2: Catalog Search & Filtering (TC-06 – TC-10)
    "test_2_1_search_valid_keyword.py",
    "test_2_2_advanced_search_price_range.py",
    "test_2_3_sort_by_price.py",
    "test_2_4_search_nonexistent_keyword.py",
    "test_2_5_empty_search_query.py",
    # Scenario 3: Product Configuration & Wishlist (TC-11 – TC-15)
    "test_3_1_add_laptop_to_cart.py",
    "test_3_2_build_your_own_computer.py",
    "test_3_3_add_to_wishlist.py",
    "test_3_4_computer_missing_hdd.py",
    "test_3_5_invalid_quantity.py",
    # Scenario 4: Shopping Cart Management & Discounts (TC-16 – TC-20)
    "test_4_1_update_item_quantity.py",
    "test_4_2_remove_item_from_cart.py",
    "test_4_3_estimate_shipping.py",
    "test_4_4_invalid_coupon_code.py",
    "test_4_5_checkout_without_terms.py",
    # Scenario 5: Checkout & Payment (TC-21 – TC-25)
    "test_5_1_billing_and_shipping_address.py",
    "test_5_2_cash_on_delivery_payment.py",
    "test_5_3_confirm_order.py",
    "test_5_4_missing_billing_fields.py",
    "test_5_5_invalid_credit_card.py",
]


def main() -> int:
    """Execute all Selenium test cases via pytest and generate JUnit XML report."""
    return pytest.main([
        *TEST_FILES,
        "-v",
        "--tb=short",
        "--junitxml=reports/junit_results.xml",
    ])


if __name__ == "__main__":
    sys.exit(main())
