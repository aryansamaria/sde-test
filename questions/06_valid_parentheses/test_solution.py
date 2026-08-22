import pytest
from solution import Solution


def test_example_1():
    assert Solution().isValid("()") is True


def test_example_2():
    assert Solution().isValid("()[]{}") is True


def test_example_3():
    assert Solution().isValid("(]") is False


def test_example_4():
    assert Solution().isValid("([)]") is False


def test_example_5():
    assert Solution().isValid("{[]}") is True


def test_single_open_bracket():
    assert Solution().isValid("(") is False


def test_single_close_bracket():
    assert Solution().isValid(")") is False


def test_nested_same_type():
    assert Solution().isValid("((()))") is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
