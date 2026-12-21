# Python interview cheatsheet

## Big-O of built-ins
- `x in set` / `x in dict`: O(1) on average. `x in list`: O(n), so avoid it inside a loop.

## Lists and slicing

## Comprehensions

## enumerate and zip

## dict and set
- Seen-set pattern: `seen = set()`. For each item, if it's already in `seen` I've found a repeat, otherwise `seen.add(item)`.

## collections: Counter, defaultdict, deque

## heapq

## Sorting with key=

## Strings

## Type hints
- `list[int]`, `set[int]` and `dict[str, int]` need no import (Python 3.9+).
- `Any` needs `from typing import Any`. LeetCode imports it for you; my own machine doesn't.

## Gotchas
- Indent comments with the code. After a comment at column 0, the editor's auto-indent moved my next line outside the function.
- Check the right container: `num in seen`, not `num in nums`.