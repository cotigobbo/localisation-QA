
import pytest
from check_translations import find_issues



def test_missing_translation():
    source = {"checkout": "Checkout"}
    target = {}

    issues = find_issues(source, target)

    assert len(issues) == 1
    assert issues[0]["issue"] == "Missing key"


def test_correct_translation():
    source = {"welcome": "Welcome, {name}!"}
    target = {"welcome": "¡Bienvenido, {name}!"}

    issues = find_issues(source, target)

    assert len(issues) == 0


def test_placeholder_mismatch():
    source = {"welcome": "Welcome, {name}!"}
    target = {"welcome": "¡Bienvenido, {nombre}!"}

    issues = find_issues(source, target)

    assert len(issues) == 1
    assert issues[0]["issue"] == "Placeholder mismatch"


def test_empty_translation():
    source = {"checkout": "Checkout"}
    target = {"checkout": "  "}

    issues = find_issues(source, target)

    assert len(issues) == 1
    assert issues[0]["issue"] == "Empty translation"

    
def test_repeated_placeholder_mismatch():
    source = {
        "greeting": "Hello {name}, goodbye {name}!"
    }

    target = {
        "greeting": "¡Hola {name}, adiós!"
    }

    issues = find_issues(source, target)

    assert len(issues) == 1
    assert issues[0]["issue"] == "Placeholder mismatch"

def test_unexpected_translation_key():
    source = {"welcome": "Welcome"}

    target = {
                "welcome": "Bienvenido",
                "goodbye": "Adiós"
}
    issues = find_issues(source, target)

    assert len(issues) == 1
    assert issues[0]["issue"] == "Unexpected translation key"

@pytest.mark.parametrize("invalid_value", [
    None,
    123,
    True,
    ["Hola"],
    {"text": "Hola"}
])
def test_invalid_translation_value(invalid_value):
    source = {"welcome": "Welcome"}
    target = {"welcome": invalid_value}

    issues = find_issues(source, target)

    assert len(issues) == 1
    assert issues[0]["issue"] == "Invalid translation value"
