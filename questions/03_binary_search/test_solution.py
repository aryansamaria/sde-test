import pytest
from solution import Solution


def test_example_1():
    assert Solution().search([-1, 0, 3, 5, 9, 12], 9) == 4


def test_example_2():
    assert Solution().search([-1, 0, 3, 5, 9, 12], 2) == -1


def test_single_element_found():
    assert Solution().search([5], 5) == 0


def test_single_element_not_found():
    assert Solution().search([5], -5) == -1


def test_target_at_start():
    assert Solution().search([1, 2, 3, 4, 5], 1) == 0


def test_target_at_end():
    assert Solution().search([1, 2, 3, 4, 5], 5) == 4


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
