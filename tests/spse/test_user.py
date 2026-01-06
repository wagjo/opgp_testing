import pytest
from spse.user import *

@pytest.fixture
def user():
    return {"first_name": "Fero",
            "last_name": "Horvát",
            "address": "Poštová 10",
            "city": "Prešov"}

def test_full_name(user):
    assert full_name(user) == "Fero Horvát"

def test_full_address(user):
    assert full_address(user) == "Poštová 10, Prešov"