import pytest

@pytest.mark.parametrize(
    "username,password",
    [
        ("practice", "SuperSecretPassword!"),
        ("admin", "admin123"),
        ("test", "test123")
    ]
)
def test_login_data(username, password):

    print(username)

    print(password)