class Solution:
    def isPalindrome(self, s: str) -> bool:
        checked = ""

        for i in s:
            if i.isalnum():
                checked += i.lower()

        return checked[::-1] == checked