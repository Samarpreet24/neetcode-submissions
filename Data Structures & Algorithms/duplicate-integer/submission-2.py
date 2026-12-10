class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numero = []
        for num in nums:
            if num in numero:
                return True
            else:
                numero.append(num)
        return False



            