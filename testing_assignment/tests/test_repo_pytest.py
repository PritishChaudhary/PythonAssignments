import os
import pytest
from src.repo import InMemoryRepo

#function scope: FRESH repo for every single test
@pytest.fixture
def repo():
    r = InMemoryRepo()
    yield r
    r.clear()

#ONE repo shared across all tests
@pytest.fixture(scope="session")
def session_repo():
    r = InMemoryRepo()
    r.clear()
    return r

#Positive:
#add item and get it back
def test_add_and_get(repo):
    repo.add("user_101", {"name": "John", "age": 25})
    assert repo.get("user_101") == {"name": "John", "age": 25}

#add multiple items
def test_add_multiple_items(repo):
    repo.add("user_101", "Seth")
    repo.add("user_102", "Alexa")
    assert repo.get("user_101") == "Seth"
    assert repo.get("user_102") == "Alexa"

#clear removes all items
def test_clear_empties_repo(repo):
    repo.add("product_01", "MacBook")
    repo.add("product_02", "iPhone")
    repo.clear()
    with pytest.raises(KeyError):
        repo.get("product_01")

#add item after clear
def test_add_after_clear(repo):
    repo.add("fruit", "apple")
    repo.clear()
    repo.add("fruit", "pineapple")
    assert repo.get("fruit") == "pineapple"

#Negative:
#adding duplicate key must raise KeyError
def test_duplicate_key_raises(repo):
    repo.add("user_101", "seth")
    with pytest.raises(KeyError):
        repo.add("user_101", "seth rollins")


#getting a missing key must raise KeyError
def test_get_missing_key_raises(repo):
    with pytest.raises(KeyError):
        repo.get("user_199")

#duplicate must NOT overwrite existing value
def test_duplicate_does_not_overwrite(repo):
    repo.add("employee_01", "Jacob")
    try:
        repo.add("employee_01", "Jacob Fatu")
    except KeyError:
        pass
    assert repo.get("employee_01") == "Jacob"

#Edgecases:

#None as a value should be allowed
def test_add_none_value(repo):
    repo.add("user_101", None)
    assert repo.get("user_101") is None

#clearing an already empty repo must not crash
def test_clear_empty_repo_safe(repo):
    repo.clear()

#get item after clear should raise KeyError
def test_get_after_clear_raises(repo):
    repo.add("product_01", "Laptop")
    repo.clear()
    with pytest.raises(KeyError):
        repo.get("product_01")

# Session: add item in first test
def test_session_repo_add(session_repo):
    session_repo.add("config_db", "mysql://localhost:3306")
    assert session_repo.get("config_db") == "mysql://localhost:3306"

# Session: data added above still exists (same session)
def test_session_repo_data_persists(session_repo):
    assert session_repo.get("config_db") == "mysql://localhost:3306"

# Check autouse fixture is working
def test_app_env_is_set():
    assert os.environ.get("APP_ENV") == "test"

# Check fake_user fixture is working
def test_fake_user(fake_user):
    assert fake_user["id"] == 1
    assert fake_user["name"] == "Test User"

