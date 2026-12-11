"""
Conftest file for testing the e_commerce app
The file contains fixtures and hooks for the app tests
"""


import pytest
from app import ECommerceApp


@pytest.fixture(scope="class")
def app():
    """App for User registration Class. App with no registered users"""
    return ECommerceApp()


@pytest.fixture(scope="class")
def registered_app():
    """App with a registered user"""
    reg_app = ECommerceApp()
    reg_app.register_user("test_user", "12345")
    return reg_app


@pytest.fixture(scope="module", autouse=True)
def module_register():
    """Module scope fixture"""
    print("\n--- test_app.py module started ---")
    yield
    print("--- test_app.py module finished ---")


def pytest_exception_interact(node, call, report):
    """Triggers when an exception occurs during test execution"""
    print("Exception occurred during test execution!")
    print(f"Test: {node.name}")
    print(f"Call: {call.excinfo}")
    print(f"Report: {report}")

    return False

def pytest_runtest_setup(item):
    """Triggers before each test execution"""
    print(f"Running Test: {item.name}")
    print(f"Fixtures: {item.fixturenames}")
    callspec = getattr(item, "callspec", None)
    if callspec:
        print(f"Parameters: {callspec.params}")
