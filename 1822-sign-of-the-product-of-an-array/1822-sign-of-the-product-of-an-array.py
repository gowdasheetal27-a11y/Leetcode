class Solution:
    def arraySign(self, nums: list[int]) -> int:
        count = 1
        for val in nums:
            if val == 0:
                return 0
            if val < 0:
                count *= -1
        return count
            