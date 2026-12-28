class Solution:
    def sumOfNumberAndReverse(self, num: int) -> bool:
        for i in range(num + 1):
            temp = i
            rev = 0
            while temp > 0:
                digit = temp % 10
                rev = rev * 10 + digit
                temp //= 10
            if i + rev == num:
                return True
        return False




        # for i in range(num + 1):
        #     rev = int(str(i) [::-1])
        #     if i + rev == num:
        #         return True
        # return False