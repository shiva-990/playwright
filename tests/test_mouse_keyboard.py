from pages.mouse_page import MousePage
import pytest

@pytest.mark.sanity
def test_hover(page):

    mouse = MousePage(page)

    mouse.open_mouse_page()

    mouse.hover_first_profile()

    assert "user1" in mouse.get_first_user()