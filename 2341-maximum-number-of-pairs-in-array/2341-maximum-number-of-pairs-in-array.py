class Solution:
    def numberOfPairs(self, nums: list[int]) -> list[int]:
        # seen = set(nums)
        





        pairs = 0
        remaining = 0

        for i in set(nums):
            count = nums.count(i)

            pairs += count // 2
            remaining += count % 2
        
        return [pairs,remaining]