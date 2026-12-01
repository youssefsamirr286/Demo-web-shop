# Demo Web Shop — Selenium Automation Test Suite

Automated Selenium + pytest test suite for [https://demowebshop.tricentis.com/](https://demowebshop.tricentis.com/), covering all 25 test cases across 5 scenarios (`1.1` – `5.5` / `TC-01` – `TC-25`). Each test case lives in its own standalone file and shares the Chrome WebDriver session and helpers in `conftest.py`.

---

## Core Files

| File | Description |
| :--- | :--- |
| `main.py` | **Main test runner.** Executes all 25 test files (`1.1` – `5.5`) sequentially via `pytest.main()`. |
| `conftest.py` | **Shared configuration, WebDriver fixture & helpers.** Defines `BASE_URL`, a `session`-scoped Chrome `driver` fixture, and reusable cart/checkout helpers. |
| `HOW_TO_TEST.md` | **Individual test guide.** Exact commands to run each of the 25 test files individually. |

---

## Test Files

### Scenario 1 — User Registration & Login (`TC-01` – `TC-05`)
| File | Test ID | Expected | Description |
| :--- | :--- | :--- | :--- |
| `test_1_1_register_new_user.py` | **1.1 (TC-01)** | **PASS** | Registers a new user and verifies login + header email. |
| `test_1_2_register_existing_email.py` | **1.2 (TC-02)** | **FAIL** | Attempts duplicate email registration and fails on `"The specified email already exists"`. |
| `test_1_3_register_password_mismatch.py` | **1.3 (TC-03)** | **FAIL** | Submits mismatched passwords and fails on confirmation validation. |
| `test_1_4_login_my_account.py` | **1.4 (TC-04)** | **PASS** | Logs in and verifies `/customer/info` (`"My account"`). |
| `test_1_5_login_wrong_details.py` | **1.5 (TC-05)** | **FAIL** | Attempts login with wrong credentials and fails on validation summary error. |

### Scenario 2 — Catalog Search & Filtering (`TC-06` – `TC-10`)
| File | Test ID | Expected | Description |
| :--- | :--- | :--- | :--- |
| `test_2_1_search_valid_keyword.py` | **2.1 (TC-06)** | **PASS** | Searches `"Laptop"` and verifies matching products appear. |
| `test_2_2_advanced_search_price_range.py` | **2.2 (TC-07)** | **PASS** | Advanced search `"Computer"` with price range `500`–`1500`. |
| `test_2_3_sort_by_price.py` | **2.3 (TC-08)** | **PASS** | Sorts `/books` by `Price: Low to High` and verifies ascending prices. |
| `test_2_4_search_nonexistent_keyword.py` | **2.4 (TC-09)** | **FAIL** | Searches `"xyz123nonexistent"` and fails when 0 items are returned. |
| `test_2_5_empty_search_query.py` | **2.5 (TC-10)** | **FAIL** | Submits blank search and fails when JS alert blocks search. |

### Scenario 3 — Product Configuration & Wishlist (`TC-11` – `TC-15`)
| File | Test ID | Expected | Description |
| :--- | :--- | :--- | :--- |
| `test_3_1_add_laptop_to_cart.py` | **3.1 (TC-11)** | **PASS** | Adds `14.1-inch Laptop` to cart and verifies cart counter increments. |
| `test_3_2_build_your_own_computer.py` | **3.2 (TC-12)** | **PASS** | Configures `Build your own computer` (2.5 GHz, 8GB, 400 GB) and verifies cart price. |
| `test_3_3_add_to_wishlist.py` | **3.3 (TC-13)** | **PASS** | Adds `Black & White Diamond Heart` to wishlist and verifies counter increments. |
| `test_3_4_computer_missing_hdd.py` | **3.4 (TC-14)** | **FAIL** | Clicks Add to cart without HDD and fails on `"Please select HDD"`. |
| `test_3_5_invalid_quantity.py` | **3.5 (TC-15)** | **FAIL** | Sets quantity to `0` and fails on `"Quantity should be positive"`. |

### Scenario 4 — Shopping Cart Management & Discounts (`TC-16` – `TC-20`)
| File | Test ID | Expected | Description |
| :--- | :--- | :--- | :--- |
| `test_4_1_update_item_quantity.py` | **4.1 (TC-16)** | **PASS** | Updates cart quantity to `3` and verifies line total & subtotal. |
| `test_4_2_remove_item_from_cart.py` | **4.2 (TC-17)** | **PASS** | Removes an item from cart and verifies counter drops to `(1)`. |
| `test_4_3_estimate_shipping.py` | **4.3 (TC-18)** | **PASS** | Estimates shipping for US / New York (`10001`). |
| `test_4_4_invalid_coupon_code.py` | **4.4 (TC-19)** | **FAIL** | Applies `"FAKECODE99"` and fails when coupon is rejected. |
| `test_4_5_checkout_without_terms.py` | **4.5 (TC-20)** | **FAIL** | Clicks Checkout without Terms of Service and fails on modal warning. |

### Scenario 5 — Checkout & Payment (`TC-21` – `TC-25`)
| File | Test ID | Expected | Description |
| :--- | :--- | :--- | :--- |
| `test_5_1_billing_and_shipping_address.py` | **5.1 (TC-21)** | **PASS** | Completes Billing & Shipping Address and advances to Payment Method. |
| `test_5_2_cash_on_delivery_payment.py` | **5.2 (TC-22)** | **PASS** | Selects COD, confirms Payment Info, and unlocks Confirm Order. |
| `test_5_3_confirm_order.py` | **5.3 (TC-23)** | **PASS** | Confirms order on final review step and verifies `/checkout/completed/` + Order Number. |
| `test_5_4_missing_billing_fields.py` | **5.4 (TC-24)** | **FAIL** | Leaves City and Zip blank on Billing step and fails on required field errors. |
| `test_5_5_invalid_credit_card.py` | **5.5 (TC-25)** | **FAIL** | Submits invalid Credit Card details and fails on validation error. |

---

## How to Run

### 1. Run All 25 Selenium Tests + Generate JUnit XML Report
```bash
pip install -r requirements.txt
python main.py
```
- Runs all 25 test cases (`1.1` – `5.5`) and outputs a JUnit XML report to `reports/junit_results.xml`.
- To run a single test file individually, see `HOW_TO_TEST.md`.

### 2. Run JMeter Load & Performance Test (`demowebshop_test.jmx`)
1. Install **Java (JDK 8+)** and **Apache JMeter** (https://jmeter.apache.org/download_jmeter.cgi).
2. Open `demowebshop_test.jmx` in JMeter UI (`jmeter -t demowebshop_test.jmx`):
   - Expand **Users (100 Users x 2 Loops)** → click **Paste Full Link in Path Below**.
   - Paste any target URL in **Path** (default: `https://demowebshop.tricentis.com/`).
   - Click **Start (▶)** and view **Load & Performance Report** (`# Samples`, `Average`, `90%/95%/99% Line`, `Throughput`, `Error %`).
3. Or run in non-GUI mode from terminal:
   ```bash
   jmeter -n -t demowebshop_test.jmx -l reports/jmeter_results.jtl -e -o reports/jmeter_html_report
   ```
