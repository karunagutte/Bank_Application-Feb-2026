import time

import pytest

from Page_Objects.login import Welcome_page
from Utilities.ReadProperties import ReadProperties

@pytest.mark.usefixtures("browser_setup")
class Test_Login_001:
 driver=None
 bank_app_site_url=ReadProperties.get_bank_app_url()
 txt_username=ReadProperties.get_username()
 txt_password=ReadProperties.get_password()



 def test_verify_url(self):
   self.driver.get(self.bank_app_site_url)
   print("Bank app opened")
   if self.driver.title=="Bank Application":
       self.driver.save_screenshot(".\\Screenshots\\Success_url_bank_app.png")
   else:
       self.driver.save_screenshot(".\\Screenshots\\Fail_url_bank_app.png")
       assert False

 def test_login_link(self):
     self.driver.get(self.bank_app_site_url)
     self.welcome_page=Welcome_page(self.driver)
     self.welcome_page.login_link()
     print(f"{self.driver.title}")
     self.welcome_page.enter_username(self.txt_username)
     self.welcome_page.enter_password(self.txt_password)
     self.welcome_page.login_click()
     time.sleep(5)
     self.driver.save_screenshot(".\\Screenshots\\Success_login_page_opened.png")

 def test_signup_link(self):
     self.driver.get(self.bank_app_site_url)
     self.welcome_page=Welcome_page(self.driver)
     self.welcome_page.signup_link()
     time.sleep(5)
     print(f"{self.driver.title}")
     self.driver.save_screenshot(".\\Screenshots\\Success_signup_page_opened.png")

