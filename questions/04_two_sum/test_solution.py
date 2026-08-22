import pytest
from solution import Solution


def normalize(pair):
    return tuple(sorted(pair))


def test_example_1():
    result = Solution().twoSum([2, 7, 11, 15], 9)
    assert normalize(result) == (0, 1)


def test_example_2():
    result = Solution().twoSum([3, 2, 4], 6)
    assert normalize(result) == (1, 2)


def test_example_3():
    result = Solution().twoSum([3, 3], 6)
    assert normalize(result) == (0, 1)


def test_negative_numbers():
    result = Solution().twoSum([-3, 4, 3, 90], 0)
    assert normalize(result) == (0, 2)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
