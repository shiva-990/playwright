import pytest
from pages.inputs_page import InputsPage


@pytest.mark.regression
def test_fill_action(page):

    
    inputs = InputsPage(page)
    inputs.open_inputs_page()

    
    inputs.enter_text("Shiva")
    inputs.enter_password("Password123")
    inputs.enter_number(100)

    
    assert "inputs" in inputs.get_url()


@pytest.mark.regression
def test_clear_action(page):

    # Arrange
    inputs = InputsPage(page)
    inputs.open_inputs_page()

    # Act
    inputs.enter_text("Playwright")
    inputs.clear_text()

    # Assert
    assert page.locator(
        inputs.Locators.TEXT_BOX
    ).input_value() == ""


@pytest.mark.regression
def test_type_action(page):

    
    inputs = InputsPage(page)
    inputs.open_inputs_page()

    
    inputs.type_text("Automation")

    
    value = page.locator(
        inputs.Locators.TEXT_BOX
    ).input_value()

    assert value == "Automation"


@pytest.mark.regression
def test_keyboard_shortcut(page):

    
    inputs = InputsPage(page)
    inputs.open_inputs_page()

    
    inputs.enter_text("Playwright")

    inputs.keyboard_shortcut("Control+A")
    inputs.keyboard_shortcut("Delete")

    
    value = page.locator(
        inputs.Locators.TEXT_BOX
    ).input_value()

    assert value == ""