from pages.common_page import CommonPage
from config import BASE_URL

class DropdownPage(CommonPage):

    URL = f"{BASE_URL}/dropdown"

    DROPDOWN = "#dropdown"

    def open_dropdown_page(self):
        self.open(self.URL)

    def select_option(self, value):
        self.select_dropdown(
            self.DROPDOWN,
            value
        )