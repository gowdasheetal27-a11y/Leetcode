class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # d = {}
        # for i in arr:
        #     d[i] = d.get(i,0) + 1
        # for i in arr:
        #     if d[i] == 1:
        #         k -= 1
        #         if k == 0:
        #             return i
        # return ""

        for i in arr:
            if arr.count(i) == 1:
                k -= 1
                if k == 0:
                    return i
        return ""