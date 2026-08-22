import pytest
from solution import Solution
from common.linked_list import build_linked_list, linked_list_to_list


def merge(l1_values, l2_values):
    l1 = build_linked_list(l1_values)
    l2 = build_linked_list(l2_values)
    result = Solution().mergeTwoLists(l1, l2)
    return linked_list_to_list(result)


def test_example_1():
    assert merge([1, 2, 4], [1, 3, 4]) == [1, 1, 2, 3, 4, 4]


def test_both_empty():
    assert merge([], []) == []


def test_one_empty():
    assert merge([], [0]) == [0]
    assert merge([0], []) == [0]


def test_different_lengths():
    assert merge([1, 5, 10], [2, 3]) == [1, 2, 3, 5, 10]


def test_negative_values():
    assert merge([-5, -2, 0], [-3, -1, 4]) == [-5, -3, -2, -1, 0, 4]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
