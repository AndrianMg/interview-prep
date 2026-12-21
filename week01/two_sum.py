class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[j] == target - nums[i]:
                    return [i, j]
        #Return an empty list if no solution found.            
        return []         
#version 2 
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i

        # Return an empty list if no solution found.
        return []    
    #Expalanation: "One pass with a dict from value to index. 
    # For each number I look up its complement. 
    # If I've already seen it, I return both indices; if not, I store the current number. 
    # O(n) time and O(n) space, so I'm trading memory for speed compared with the O(n²) brute force."