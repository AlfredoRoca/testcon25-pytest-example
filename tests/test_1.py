import pytest


@pytest.mark.xray("DXJ-1")
def test_1():
    #marks = []
    marks=[55,88,78,90,79]
    assert len(marks) != 0,"List is empty."
    return sum(marks)/len(marks)
