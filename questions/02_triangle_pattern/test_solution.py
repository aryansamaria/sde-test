import pytest
from solution import Solution


def test_example_1():
    assert Solution().trianglePattern(4) == ["*", "**", "***", "****"]


def test_example_2():
    assert Solution().trianglePattern(1) == ["*"]


def test_n_equals_5():
    result = Solution().trianglePattern(5)
    assert len(result) == 5
    for i, row in enumerate(result, start=1):
        assert row == "*" * i


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
