class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(i.lower() for i in s if i.isalnum())
        flipped = str()

        for i in s[::-1]:
            flipped+= i
            
        if s == flipped:
            return True 
        else:
            return False
        