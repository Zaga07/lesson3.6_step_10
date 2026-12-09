from selenium.webdriver.common.by import By
import time

url = 'https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/'
def test_1(browser):
    browser.get(url)
    time.sleep(30)
    assert browser.find_elements(By.CSS_SELECTOR, "button.btn-primary"), 'Элемент не найден'