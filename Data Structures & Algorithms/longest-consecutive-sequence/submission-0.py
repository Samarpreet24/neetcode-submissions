class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0

        for n in seen:
            if n-1 in seen:
                continue

            lenght = 1
            while n +lenght in seen:
                lenght +=1 
            longest = max(longest, lenght)
        return longest

