import sys

import pytest
import os
import logging

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

@pytest.fixture(autouse=True)
def setup_test_environment():
    #SET environment variable
    os.environ["APP_ENV"] = "test"
    #CONFIGURE logging to DEBUG level
    logging.basicConfig(level=logging.DEBUG)
    logging.getLogger().setLevel(logging.DEBUG)
    logging.debug("APP_ENV set to test, logging level set to DEBUG")

    yield
    #CLEANUP after test
    del os.environ["APP_ENV"]

@pytest.fixture
def fake_user():
    return {
        "id": 1,
        "name": "Test User"
    }
