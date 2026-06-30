from playwright.sync_api import expect


class CommonPage:

    def __init__(self, page):
        self.page = page

    # -----------------------------
    # Navigation
    # -----------------------------

    def open(self, url):
        self.page.goto(url)
        self.page.wait_for_load_state("domcontentloaded")

    def refresh(self):
        self.page.reload()

    def back(self):
        self.page.go_back()

    def forward(self):
        self.page.go_forward()

    def press(self, key):
        self.page.keyboard.press(key)

    def check(self, locator):
        element = self.page.locator(locator)
        element.wait_for()
        element.check()

    def uncheck(self, locator):
        element = self.page.locator(locator)
        element.wait_for()
        element.uncheck()
    
    

    def select_dropdown(self, locator, value):
        element = self.page.locator(locator)
        element.wait_for()
        element.select_option(value)



    def hover(self, locator):
        element = self.page.locator(locator)
        element.wait_for()
        element.hover()


    def double_click(self, locator):
        element = self.page.locator(locator)
        element.wait_for()
        element.dblclick()


    def right_click(self, locator):
        element = self.page.locator(locator)
        element.wait_for()
        element.click(button="right")


    def drag_and_drop(self, source, target):
        source_element = self.page.locator(source)
        target_element = self.page.locator(target)

        source_element.drag_to(target_element)
    

    def click(self, locator):
        element = self.page.locator(locator)
        element.wait_for()
        element.click()

    def fill(self, locator, value):
        element = self.page.locator(locator)
        element.wait_for()
        element.fill(value)

    def clear(self, locator):
        element = self.page.locator(locator)
        element.wait_for()
        element.clear()

    def type(self, locator, value):
        element = self.page.locator(locator)
        element.wait_for()
        element.type(value)


    def wait_for_element(self, locator):
        self.page.locator(locator).wait_for()

    def wait_for_page_load(self):
        self.page.wait_for_load_state("load")



    def get_text(self, locator):
        return self.page.locator(locator).text_content()

    def get_title(self):
        return self.page.title()

    def get_url(self):
        return self.page.url

    def is_visible(self, locator):
        return self.page.locator(locator).is_visible()

    def get_count(self, locator):
        return self.page.locator(locator).count()


    def assert_visible(self, locator):
        expect(
            self.page.locator(locator)
        ).to_be_visible()

    def assert_text(self, locator, text):
        expect(
            self.page.locator(locator)
        ).to_have_text(text)

    def assert_contains_text(self, locator, text):
        expect(
            self.page.locator(locator)
        ).to_contain_text(text)

    def assert_title(self, title):
        expect(self.page).to_have_title(title)

    def assert_url(self, url):
        expect(self.page).to_have_url(url)