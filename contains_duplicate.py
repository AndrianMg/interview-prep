class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen: set[int] = set()
        # the loop through nums one number at a time
        for num in nums:
            if num in seen: 
                return True

            seen.add(num)

        return False  