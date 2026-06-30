from pages.dropdown_page import DropdownPage


def test_dropdown(page):

    dropdown = DropdownPage(page)

    dropdown.open_dropdown_page()

    dropdown.select_option("1")

    assert page.locator(
        dropdown.DROPDOWN
    ).input_value() == "1"
from pages.checkbox_page import CheckboxPage


def test_checkbox(page):

    checkbox = CheckboxPage(page)

    checkbox.open_checkbox_page()

    checkbox.check_first()

    assert page.locator(
        checkbox.CHECKBOX1
    ).is_checked()

def test_uncheck(page):

    checkbox = CheckboxPage(page)

    checkbox.open_checkbox_page()

    checkbox.uncheck_second()

    assert not page.locator(
        checkbox.CHECKBOX2
    ).is_checked()