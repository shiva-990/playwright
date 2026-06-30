from config import BASE_URL
from pages.common_page import CommonPage


class LoginPage(CommonPage):

    URL = f"{BASE_URL}/login"

    class Locators:

        USERNAME = "#username"

        PASSWORD = "#password"

        LOGIN_BUTTON = "button[type='submit']"

        FLASH_MESSAGE = "#flash"

    def open_login_page(self):
        self.open(self.URL)

    def login(self, username, password):

        self.fill(
            self.Locators.USERNAME,
            username
        )

        self.fill(
            self.Locators.PASSWORD,
            password
        )

        self.click(
            self.Locators.LOGIN_BUTTON
        )

    def get_flash_message(self):

        return self.get_text(
            self.Locators.FLASH_MESSAGE
        )

    def verify_login(self):

        self.assert_visible(
            self.Locators.FLASH_MESSAGE
        )