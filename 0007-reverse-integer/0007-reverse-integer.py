class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        sign = -1 if x < 0 else 1
        x = abs(x)

        while x > 0:
            i = x % 10

            if res > (2**31 - 1 - i) // 10:
                return 0

            res = res * 10 + i
            x = x // 10

        return res * sign