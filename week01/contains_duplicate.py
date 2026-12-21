"""
Contains Duplicate - https://leetcode.com/problems/contains-duplicate/
Date: 2026-12-21 | Time taken: 05:20 | Hints: yes
Approach: walk the list once, keeping a set of numbers already seen.
If the current number is already in the set, there's a duplicate.
Complexity: time O(n), space O(n)
"""


class Solution:  # pylint: disable=too-few-public-methods
    """LeetCode solution class."""

    def containsDuplicate(self, nums: list[int]) -> bool:  # pylint: disable=invalid-name
        """Return True if any value appears at least twice in nums."""
        seen: set[int] = set()
        # the loop through nums one number at a time
        for num in nums:
            if num in seen:
                return True

            seen.add(num)

        return False


if __name__ == "__main__":
    solution = Solution()
    assert solution.containsDuplicate([1, 2, 3, 1]) is True
    assert solution.containsDuplicate([1, 2, 3, 4]) is False
    assert solution.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    assert solution.containsDuplicate([7]) is False
    print("all tests passed")
