import pytest

# Test 1: Sadharana Math check
def test_addition():
    a = 10
    b = 20
    assert a + b == 30  # Idhu Pass aaganum
    print("Addition Correct dhaan!")

# Test 2: Oru venumne Fail aagura test (Validation ku)
def test_login_title():
    expected = "Google"
    actual = "Yahoo"
    # Idhu Fail aagum, appo dhaan unaku report epdi varum nu theriyum
    assert actual == expected, "Title Match Aagala Machi!"