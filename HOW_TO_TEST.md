# How to Test Each File Individually

Run all 25 tests together:
```powershell
& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\main.py"
```

Or run any single test file directly with Python (or `pytest <filename> -v`):

| Test | File | Expected | Command |
| :--- | :--- | :--- | :--- |
| **1.1 (TC-01)** | `test_1_1_register_new_user.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_1_1_register_new_user.py"` |
| **1.2 (TC-02)** | `test_1_2_register_existing_email.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_1_2_register_existing_email.py"` |
| **1.3 (TC-03)** | `test_1_3_register_password_mismatch.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_1_3_register_password_mismatch.py"` |
| **1.4 (TC-04)** | `test_1_4_login_my_account.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_1_4_login_my_account.py"` |
| **1.5 (TC-05)** | `test_1_5_login_wrong_details.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_1_5_login_wrong_details.py"` |
| **2.1 (TC-06)** | `test_2_1_search_valid_keyword.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_1_search_valid_keyword.py"` |
| **2.2 (TC-07)** | `test_2_2_advanced_search_price_range.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_2_advanced_search_price_range.py"` |
| **2.3 (TC-08)** | `test_2_3_sort_by_price.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_3_sort_by_price.py"` |
| **2.4 (TC-09)** | `test_2_4_search_nonexistent_keyword.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_4_search_nonexistent_keyword.py"` |
| **2.5 (TC-10)** | `test_2_5_empty_search_query.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_5_empty_search_query.py"` |
| **3.1 (TC-11)** | `test_3_1_add_laptop_to_cart.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_3_1_add_laptop_to_cart.py"` |
| **3.2 (TC-12)** | `test_3_2_build_your_own_computer.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_3_2_build_your_own_computer.py"` |
| **3.3 (TC-13)** | `test_3_3_add_to_wishlist.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_3_3_add_to_wishlist.py"` |
| **3.4 (TC-14)** | `test_3_4_computer_missing_hdd.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_3_4_computer_missing_hdd.py"` |
| **3.5 (TC-15)** | `test_3_5_invalid_quantity.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_3_5_invalid_quantity.py"` |
| **4.1 (TC-16)** | `test_4_1_update_item_quantity.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_4_1_update_item_quantity.py"` |
| **4.2 (TC-17)** | `test_4_2_remove_item_from_cart.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_4_2_remove_item_from_cart.py"` |
| **4.3 (TC-18)** | `test_4_3_estimate_shipping.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_4_3_estimate_shipping.py"` |
| **4.4 (TC-19)** | `test_4_4_invalid_coupon_code.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_4_4_invalid_coupon_code.py"` |
| **4.5 (TC-20)** | `test_4_5_checkout_without_terms.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_4_5_checkout_without_terms.py"` |
| **5.1 (TC-21)** | `test_5_1_billing_and_shipping_address.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_5_1_billing_and_shipping_address.py"` |
| **5.2 (TC-22)** | `test_5_2_cash_on_delivery_payment.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_5_2_cash_on_delivery_payment.py"` |
| **5.3 (TC-23)** | `test_5_3_confirm_order.py` | **PASS** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_5_3_confirm_order.py"` |
| **5.4 (TC-24)** | `test_5_4_missing_billing_fields.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_5_4_missing_billing_fields.py"` |
| **5.5 (TC-25)** | `test_5_5_invalid_credit_card.py` | **FAIL** | `& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_5_5_invalid_credit_card.py"` |
