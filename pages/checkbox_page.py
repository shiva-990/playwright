from pages.common_page import CommonPage
from config import BASE_URL

class CheckboxPage(CommonPage):

    URL = f"{BASE_URL}/checkboxes"

    CHECKBOX1 = "input[type='checkbox'] >> nth=0"
    CHECKBOX2 = "input[type='checkbox'] >> nth=1"

    def open_checkbox_page(self):
        self.open(self.URL)

    def check_first(self):
        self.check(self.CHECKBOX1)

    def uncheck_first(self):
        self.uncheck(self.CHECKBOX1)

    def check_second(self):
        self.check(self.CHECKBOX2)

    def uncheck_second(self):
        self.uncheck(self.CHECKBOX2)