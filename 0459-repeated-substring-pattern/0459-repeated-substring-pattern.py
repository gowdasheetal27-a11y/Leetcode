class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        for i in range(1,n//2 +1):
            if n % i == 0:
                sub = s[:i]
                if sub * (n // i) == s:
                    return True
        return False







        # res = ""
        # for i in s:
        #     res += s
        #     if i in res:
        #         return True
        #     return False