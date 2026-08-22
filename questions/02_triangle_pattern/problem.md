# 2. Triangle Pattern

Given an integer `n`, return a list of `n` strings representing a right-angled
triangle made of `*` characters, where row `i` (1-indexed) contains `i` stars.

## Example 1

```
Input: n = 4
Output:
[
  "*",
  "**",
  "***",
  "****"
]
```

Printed, this looks like:

```
*
**
***
****
```

## Example 2

```
Input: n = 1
Output: ["*"]
```

## Constraints

- `1 <= n <= 100`

## Notes

- Return the rows as a list of strings (don't just `print` them) so the
  tests can check your output — but feel free to also print the triangle
  to visually confirm it looks right.
