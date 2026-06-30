import pytest
from selenium import webdriver
from pages.login_page import LoginPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_successful_login(driver):
    
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url
    

def test_locked_out_user(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")
    err_txt = login_page.get_error_message()
    assert "locked" in err_txt.lower()


def test_empty_username(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("", "secret_sauce")
    err_txt = login_page.get_error_message()
    assert "username is required" in err_txt.lower()
    

def test_wrong_pw(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "123")
    err_txt = login_page.get_error_message()
    assert "username and password do not match" in err_txt.lower()