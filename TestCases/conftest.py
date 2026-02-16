import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture(scope="class")
def browser_setup(request):
    browser=request.config.getoption("--browser")
    print("Opening Browser")
    if browser=="firefox":
        print("Launching Firefox Browser")
        driver=webdriver.Firefox()
    elif browser=="chrome":
        print("Launching Crome Browser")
        driver=webdriver.Chrome()
    elif browser=="edge":
        print("Launching Edge Browser")
        driver=webdriver.Edge()
    elif browser=="headless":
        print("Launching Headless Browser")
        chrome_options=webdriver.ChromeOptions()
        chrome_options.add_argument("--headless")
        driver=webdriver.Chrome(options=chrome_options)
    else:
        print("Launching Chrome Browser")
        driver=webdriver.Chrome()
    driver.maximize_window()
    request.cls.driver = driver
    yield driver

    print("Closing Browser")

    driver.quit()


