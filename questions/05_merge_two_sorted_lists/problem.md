# 5. Merge Two Sorted Lists

You are given the heads of two sorted linked lists `list1` and `list2`.

Merge the two lists into one **sorted** list. The list should be made by
splicing together the nodes of the first two lists.

Return the head of the merged linked list.

## Example 1

```
Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]
```

## Example 2

```
Input: list1 = [], list2 = []
Output: []
```

## Example 3

```
Input: list1 = [], list2 = [0]
Output: [0]
```

## Constraints

- The number of nodes in both lists is in the range `[0, 50]`.
- `-100 <= Node.val <= 100`
- Both `list1` and `list2` are sorted in non-decreasing order.

## Notes

The `ListNode` class is already defined for you in `common/linked_list.py`
and imported in `solution.py` — you don't need to write it yourself, just
like on LeetCode. Helper functions `build_linked_list` and
`linked_list_to_list` are also provided there in case you want to write your
own quick manual tests, but the official tests already handle conversion for
you.
