# Demo Web Shop — Selenium Automation Test Suite

Automated Selenium + pytest test suite for [https://demowebshop.tricentis.com/](https://demowebshop.tricentis.com/), covering **Catalog Search & Filtering (Tests 2.1 – 2.5)**, **Shopping Cart (Tests 4.1 – 4.5)**, and **Checkout & Payment (Tests 5.1 – 5.3, 5.5)**.

---

## Project Files

| File | Test ID | Description |
| :--- | :--- | :--- |
| `main.py` | — | **Main test runner.** Executes all test files sequentially via `pytest.main()` and returns the exit code. |
| `conftest.py` | — | **Shared configuration, WebDriver fixture & checkout helpers.** Defines `BASE_URL`, a `session`-scoped Chrome `driver` fixture, and reusable guest checkout helpers (`start_guest_checkout`, `complete_billing_and_shipping`). |
| `test_2_1_search_valid_keyword.py` | **2.1 (TC-06)** | **Pass — Search with valid product keyword.** Enters `"Laptop"` in `#small-searchterms`, clicks **Search**, and verifies matching products (e.g., `14.1-inch Laptop`) are displayed. |
| `test_2_2_advanced_search_price_range.py` | **2.2 (TC-07)** | **Pass — Advanced search with price range filter.** Navigates to `/search`, enters `"Computer"` in `#Q`, enables **Advanced search** (`#As`), sets **Price From** (`#Pf`) to `500` and **Price To** (`#Pt`) to `1500`, submits, and verifies all returned prices are within `500.00`–`1500.00`. |
| `test_2_3_sort_by_price.py` | **2.3 (TC-08)** | **Pass — Sort category products by price.** Navigates to `/books`, selects `"Price: Low to High"` from `#products-orderby`, waits for `.product-grid`, and verifies prices are in ascending order. |
| `test_2_4_search_nonexistent_keyword.py` | **2.4 (TC-09)** | **Neg/Fail — Search with non-existent keyword.** Enters `"xyz123nonexistent"` in `#small-searchterms`, clicks **Search**, and verifies zero items are returned along with `"No products were found that matched your criteria."`. |
| `test_2_5_empty_search_query.py` | **2.5 (TC-10)** | **Neg/Fail — Submit empty search query.** Leaves `#small-searchterms` blank, clicks **Search**, catches the JS alert `"Please enter some search keyword"`, dismisses it, and verifies search is blocked. |
| `test_scenario4_cart.py` | **4.1–4.5 (TC-16–TC-20)** | Tests cart quantity updates, item removal, shipping estimates, invalid coupons, and checkout without accepting terms. |
| `test_5_1_billing_and_shipping_address.py` | **5.1 (TC-21)** | **Pass — Complete Billing & Shipping Address steps.** Adds an item to cart, checks out as guest, fills required Billing Address fields (Country, City, Address 1, Zip, Phone), and verifies smooth progression to Shipping Method and Payment Method steps. |
| `test_5_2_cash_on_delivery_payment.py` | **5.2 (TC-22)** | **Pass — Select Cash On Delivery (COD) payment.** Chooses Cash On Delivery (`Payments.CashOnDelivery`), confirms Payment Information, and verifies the COD payment fee summary is displayed and Confirm Order is unlocked. |
| `test_5_3_select_shipping_method.py` | **5.3 (TC-23)** | **Pass — Select shipping method.** Chooses Next Day Air and verifies that the Payment Method step opens. |
| `test_5_5_invalid_credit_card.py` | **5.5 (TC-25)** | **Neg/Fail — Submit Credit Card payment with invalid card details.** Selects Credit Card (`Payments.Manual`), enters an invalid card number and earliest expiration date, clicks Continue, and verifies validation errors (`"Wrong card number"` / `"Card is expired"`) block progression. |

---

## Prerequisites

- Python 3.x
- Google Chrome installed
- Virtual environment with `selenium`, `pytest`, and `webdriver-manager`:

```powershell
pip install selenium pytest webdriver-manager
```

---

## How to Run

### Run all tests via `main.py`
```powershell
python main.py
```

### Run any individual test file
```powershell
python -m pytest test_scenario4_cart.py test_5_3_select_shipping_method.py -v
```
