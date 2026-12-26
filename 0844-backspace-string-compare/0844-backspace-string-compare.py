class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def check(string):
            ans = []
            for i in string:
                if i == "#":
                    if ans:
                        ans.pop()
                else:
                    ans.append(i)
            return "".join(ans)
        return check(s) == check(t)




        # res1 = ""
        # res2 = ""
        # for i in s:
        #     if i == "#":
        #         res1 = res1[:-1]
        #     else:
        #         res1 += i
                
        # for i in t:
        #     if i == "#":
        #         res2 = res2[:-1]
        #     else:
        #         res2 += i
        # return res1 == res2
            
        
