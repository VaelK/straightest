
def inc(x):
    return x + 1
def dec(x):
    return x - 1
def mul(x):
    return x * 2


def test_answer_inc():
    assert inc(3) == 4

def test_answer_dec():
    assert dec(3) == 2

def test_answer_mul():
    assert mul(3) == 8

if __name__ == "__main__":
    import pytest
    pytest.main([__file__])