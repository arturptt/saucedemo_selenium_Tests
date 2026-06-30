# Saucedemo selenium test

Saucedemo webpage 4 basic tests

## What is tested

 - [x] successful login with valid credentials
 - [x] unsuccessful login using a locked out user
 - [x] unsuccessful login using no username
 - [x] unsuccessful login using wrong password

## Technologies used

 - [x] Python
 - [x] Selenium 
 - [x] Pytest

## How to use

1. Clone repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run the tests: `python -m pytest tests/test_login.py -v`


## Structure selection

I seperated page logic into `login_page.py` and kept the tests in `test_login.py`.

This means if saucedemo will changes an element's ID or its layout, I will only have to change `login_page.py` once instead of changing the same locator in every test that is using it.