from config import NEW_URL

from pages.common_page import CommonPage


class MousePage(CommonPage):

    URL = f"{NEW_URL}/hovers"

    class Locators:

        FIRST_PROFILE = ".figure"

        USER_NAME = "h5"

    def open_mouse_page(self):

        self.open(self.URL)

    def hover_first_profile(self):

        self.page.locator(
            self.Locators.FIRST_PROFILE
        ).first.hover()

    def get_first_user(self):

        return self.page.locator(
            self.Locators.USER_NAME
        ).first.text_content()