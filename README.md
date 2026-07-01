# Saucedemo selenium test

Automated test that covers user login and cart functionality!

## What is tested

 - [x] successful login with valid credentials
 - [x] unsuccessful login using a locked out user
 - [x] unsuccessful login using no username
 - [x] unsuccessful login using wrong password
 - [x] addition of one product to shopping cart
 - [x] addition of multiple products to shopping cart
 - [x] removal of product from shopping cart
 
## Technologies used

 - [x] Python
 - [x] Selenium 
 - [x] Pytest

## How to use

1. Clone repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run the tests: `python -m pytest tests/ -v`


## Structure selection

I separated page logic into `login_page.py`, `inventory_page.py` and kept the tests in `test_login.py` & `test_cart.py`.

This means if saucedemo will changes an element's ID or its layout, I will only have to change `login_page.py` or `inventory_page.py` once instead of 
changing the same locator in every test that uses it.