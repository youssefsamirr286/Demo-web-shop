# How to Test Each File Individually

The commands below run the test suite from the repository root. Negative tests are marked as expected failures in their test descriptions.

---

## Run All Tests Together
```powershell
& "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\main.py"
```

---

## Individual Test Files

### Shopping cart tests (TC-16–TC-20)
- **What they test:** Update cart quantities, remove items, estimate shipping, reject an invalid coupon, and block checkout when terms are not accepted.
- **Run with pytest:**
  ```powershell
  python -m pytest test_scenario4_cart.py -v
  ```

### Shipping method test (TC-23)
- **What it tests:** Selects Next Day Air and verifies that checkout advances to Payment Method.
- **Run with pytest:**
  ```powershell
  python -m pytest test_5_3_select_shipping_method.py -v
  ```

### 1. `test_2_1_search_valid_keyword.py` (TC-06 — Expected: **PASS**)
- **What it tests:** Enters `"Laptop"` in the search bar, clicks Search, and verifies matching products are displayed.
- **Run with Python:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_1_search_valid_keyword.py"
  ```
- **Run with pytest:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" -m pytest "d:\Semester 7\SeleniumTest\test_2_1_search_valid_keyword.py" -v
  ```

---

### 2. `test_2_2_advanced_search_price_range.py` (TC-07 — Expected: **PASS**)
- **What it tests:** Searches `"Computer"`, enables **Advanced search**, sets Price From `500` to `1500`, and verifies all results are priced within `500.00`–`1500.00`.
- **Run with Python:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_2_advanced_search_price_range.py"
  ```
- **Run with pytest:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" -m pytest "d:\Semester 7\SeleniumTest\test_2_2_advanced_search_price_range.py" -v
  ```

---

### 3. `test_2_3_sort_by_price.py` (TC-08 — Expected: **PASS**)
- **What it tests:** Navigates to `/books`, selects **Sort by: Price: Low to High**, and verifies products reorder in ascending price order.
- **Run with Python:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_3_sort_by_price.py"
  ```
- **Run with pytest:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" -m pytest "d:\Semester 7\SeleniumTest\test_2_3_sort_by_price.py" -v
  ```

---

### 4. `test_2_4_search_nonexistent_keyword.py` (TC-09 — Expected: **FAIL**)
- **What it tests:** Searches `"xyz123nonexistent"` and **fails** because zero products are found (`"No products were found that matched your criteria."`).
- **Run with Python:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_4_search_nonexistent_keyword.py"
  ```
- **Run with pytest:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" -m pytest "d:\Semester 7\SeleniumTest\test_2_4_search_nonexistent_keyword.py" -v
  ```

---

### 5. `test_2_5_empty_search_query.py` (TC-10 — Expected: **FAIL**)
- **What it tests:** Submits an empty search query and **fails** because the browser/JS alert `"Please enter some search keyword"` blocks the search.
- **Run with Python:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_2_5_empty_search_query.py"
  ```
- **Run with pytest:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" -m pytest "d:\Semester 7\SeleniumTest\test_2_5_empty_search_query.py" -v
  ```

---

### 6. `test_5_1_billing_and_shipping_address.py` (TC-21 — Expected: **PASS**)
- **What it tests:** Completes Billing & Shipping Address steps (Country, City, Address 1, Zip, Phone) and verifies progression to Shipping Method and Payment Method.
- **Run with Python:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_5_1_billing_and_shipping_address.py"
  ```
- **Run with pytest:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" -m pytest "d:\Semester 7\SeleniumTest\test_5_1_billing_and_shipping_address.py" -v
  ```

---

### 7. `test_5_2_cash_on_delivery_payment.py` (TC-22 — Expected: **PASS**)
- **What it tests:** Selects **Cash On Delivery (COD)**, confirms Payment Information, and verifies the COD payment fee summary is displayed and Confirm Order is unlocked.
- **Run with Python:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_5_2_cash_on_delivery_payment.py"
  ```
- **Run with pytest:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" -m pytest "d:\Semester 7\SeleniumTest\test_5_2_cash_on_delivery_payment.py" -v
  ```

---

### 8. `test_5_5_invalid_credit_card.py` (TC-25 — Expected: **FAIL**)
- **What it tests:** Selects **Credit Card**, enters an invalid card number and expired date, clicks Continue, and **fails** because payment validation rejects it (`"Wrong card number"` / `"Card is expired"`).
- **Run with Python:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" "d:\Semester 7\SeleniumTest\test_5_5_invalid_credit_card.py"
  ```
- **Run with pytest:**
  ```powershell
  & "d:\Semester 7\SeleniumTest\.venv\Scripts\python.exe" -m pytest "d:\Semester 7\SeleniumTest\test_5_5_invalid_credit_card.py" -v
  ```
