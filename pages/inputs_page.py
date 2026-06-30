from config import BASE_URL

from pages.common_page import CommonPage


class InputsPage(CommonPage):

    URL = f"{BASE_URL}/inputs"

    class Locators:

        TEXT_BOX = "#input-text"

        PASSWORD_BOX = "#input-password"

        NUMBER_BOX = "#input-number"

    def open_inputs_page(self):

        self.open(self.URL)

    def enter_text(self, text):

        self.fill(
            self.Locators.TEXT_BOX,
            text
        )

    def enter_password(self, password):

        self.fill(
            self.Locators.PASSWORD_BOX,
            password
        )

    def enter_number(self, number):

        self.fill(
            self.Locators.NUMBER_BOX,
            str(number)
        )

    def clear_text(self):

        self.clear(
            self.Locators.TEXT_BOX
        )

    def type_text(self, text):

        self.type(
            self.Locators.TEXT_BOX,
            text
        )

    def keyboard_shortcut(self, key):

        self.press(key)