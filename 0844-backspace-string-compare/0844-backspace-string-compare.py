class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        res1 = ""
        res2 = ""
        for i in s:
            if i == "#":
                res1 = res1[:-1]
            else:
                res1 += i
                
        for i in t:
            if i == "#":
                res2 = res2[:-1]
            else:
                res2 += i
        return res1 == res2
            
        
