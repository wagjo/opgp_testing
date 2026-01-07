import pytest
from hypothesis import given, strategies as st
from spse.util import *

def test_faktorial():
    assert faktorial(0) == 1
    assert faktorial(1) == 1
    assert faktorial(2) == 2
    assert faktorial(3) == 6
    assert faktorial(4) == 24
    assert faktorial(5) == 120

def test_fib():
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(3) == 2

@given(st.text())
def test_obrat_all(s):
    assert obrat(obrat(s)) == s

def test_obrat():
    assert obrat("ahoj") == "joha"
    assert obrat("") == ""
    assert obrat("a") == "a"

def test_delenie():
    assert 2 / 2 == 1
    with pytest.raises(ZeroDivisionError):
        2 / 0

@pytest.mark.parametrize("hodnoty, ocakavany", [
    ([1, 2, 3], 2.0),
    ([1.0, 2.0, 3.0], 2.0),
    ([0.1, 0.2, 0.3], 0.2),
    ([0.1 + 0.2, 0.3], 0.3),
    ([1e10 + 1, 1e10], 1e10 + 0.5),
    ([], 0.0),
])
def test_priemer(hodnoty, ocakavany):
    vysledok = priemer(hodnoty)

    # assert vysledok == ocakavany  # ERROR
    assert vysledok == pytest.approx(ocakavany) # OK

    # assert vysledok == pytest.approx(ocakavany, abs=1e-9)     # absolútna tolerancia
    # assert vysledok == pytest.approx(ocakavany, rel=1e-6)     # relatívna tolerancia
    # assert vysledok == pytest.approx(ocakavany, abs=1e-10, rel=1e-8)