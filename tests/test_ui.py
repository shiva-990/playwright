import pytest

from pages.login_page import LoginPage


@pytest.mark.smoke
def test_successful_login(page):


    login = LoginPage(page)

    login.open_login_page()

    login.login(
        "practice",
        "SuperSecretPassword!"
    )


    login.verify_login()

    assert "logged into a secure area!" in login.get_flash_message()