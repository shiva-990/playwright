from pages.common_page import CommonPage
from config import BASE_URL

class FormPage(CommonPage):

    URL = f"{BASE_URL}/forms"

  
    TEXT_INPUT = "#input-text"
    PASSWORD_INPUT = "#input-password"
    NUMBER_INPUT = "#input-number"

    COUNTRY_DROPDOWN = "#country"


    CHECKBOX1 = "#checkbox1"
    CHECKBOX2 = "#checkbox2"

    RADIO_BLUE = "#blue"
    RADIO_RED = "#red"

    def enter_text(self, text):

        self.fill(self.TEXT_INPUT, text)

    def enter_password(self, password):

        self.fill(self.PASSWORD_INPUT, password)

    def enter_number(self, number):

        self.fill(self.NUMBER_INPUT, str(number))

    def select_country(self, country):

        self.select_dropdown(
            self.COUNTRY_DROPDOWN,
            country
        )

    def select_checkbox1(self):

        self.check(self.CHECKBOX1)

    def unselect_checkbox1(self):

        self.uncheck(self.CHECKBOX1)

    def select_checkbox2(self):

        self.check(self.CHECKBOX2)

    def select_blue(self):

        self.check(self.RADIO_BLUE)

    def select_red(self):

        self.check(self.RADIO_RED)