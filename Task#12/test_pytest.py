#Task#4

import pytest

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == pytest.approx(32)
    assert celsius_to_fahrenheit(100) == pytest.approx(212)


#Task#5

users = {
    "ana": "1234",
    "nika": "abcd"
}


def login(username, password):
    if username not in users:
        raise ValueError("მომხმარებელი არ არსებობს")

    if users[username] != password:
        raise ValueError("არასწორი პაროლი")

    return True


def test_wrong_user():
    with pytest.raises(ValueError):
        login("Data", "1234")


def test_wrong_password():
    with pytest.raises(ValueError):
        login("ana", "0000")


def test_correct_login():
    assert login("ana", "1234") is True


#Task#6

def is_valid_email(email):
    return "@" in email and "." in email


@pytest.mark.parametrize(
    "email, expected",
    [
        ("test@gmail.com", True),
        ("ana@yahoo.com", True),
        ("wrongemail", False),
        ("test@gmail", False),
        ("test.com", False),
    ]
)
def test_email_validation(email, expected):
    assert is_valid_email(email) == expected