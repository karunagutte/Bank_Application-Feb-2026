from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class Welcome_page:

    text_login_link="//a[normalize-space()='Login']"
    text_signup_link="//a[normalize-space()='Sign Up']"
    text_username="//input[@id='username']"
    text_password="//input[@id='password']"
    login_click_xpath="//button[@id='loginButton']"


    def __init__(self,driver):
        self.driver=driver
        wait=WebDriverWait(driver,10)

    def login_link(self):
        self.driver.find_element(By.XPATH,self.text_login_link).click()

    def signup_link(self):
        self.driver.find_element(By.XPATH,self.text_signup_link).click()

    def enter_username(self,username):
        self.driver.find_element(By.XPATH,self.text_username).send_keys(username)

    def enter_password(self,password):
        self.driver.find_element(By.XPATH,self.text_password).send_keys(password)

    def login_click(self):
        self.driver.find_element(By.XPATH,self.login_click_xpath).click()



