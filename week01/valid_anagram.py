class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Step 1: Check lengths
        if len(s) != len(t):
            return False

        # Step 2: Count characters in s
        count = {}

        for char in s:
            count[char] = count.get(char, 0) + 1

        # Step 3: Subtract characters in t
        for char in t:
            count[char] = count.get(char, 0) - 1
            if count[char] < 0:
                return False

        # Step 4: All characters matched
        return True
#version 2 
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       return sorted(s) == sorted(t)
#Complexity: O(n) time, because you go through each string once. 
# Space is O(1) for lowercase letters (at most 26 keys), or O(k) for k distinct characters in general.
#"Why don't you check that every count is zero at the end?" Answer: the lengths are equal, 
# so the counts start at a total of len(s), and you subtract exactly that many times. 
# If no count ever goes below 0 and they add up to 0, every count must be exactly 0.