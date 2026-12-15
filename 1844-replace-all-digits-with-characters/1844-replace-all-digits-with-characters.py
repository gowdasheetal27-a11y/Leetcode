class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ""
        for i in range(len(s)):
            ch = s[i]
            if i > 0 and ch.isdigit():
                rep = chr(ord(s[i-1]) + int(ch))
                res += rep
            else:
                res += ch
        return res