class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join([x if x.isalnum() else "" for x in s]).lower()
        return s==s[::-1]