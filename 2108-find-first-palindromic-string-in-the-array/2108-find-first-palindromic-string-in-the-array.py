class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        for word in words:
            rev = word[::-1]
            if word == rev:
                return word
        return ""
        # for word in words:
        #     if word == word[::-1]:
        #         return word
        # return ""