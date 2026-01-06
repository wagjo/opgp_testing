from hypothesis import given, strategies as st
from spse.tvary import *

def test_obvod_stvorca():
    assert obvod_stvorca(1) == 4

@given(st.integers())
def test_obvod_stvorca_all(x):
    assert obvod_stvorca(x) == obvod_obdlznika(x, x)
