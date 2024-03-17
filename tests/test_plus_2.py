import pytest

@pytest.fixture
def input_value():
    return 9

@pytest.mark.xray('DXJ-2')
def test_plus_2(input_value):
    result = input_value+2
    assert result == input_value+2
