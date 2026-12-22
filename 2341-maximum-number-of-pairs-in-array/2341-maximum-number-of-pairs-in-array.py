class Solution:
    def numberOfPairs(self, nums: list[int]) -> list[int]:
        seen = set()
        pairs = 0
        for num in nums:
            if num in seen:
                pairs += 1
                seen.remove(num)
            else:
                seen.add(num)
        return [pairs,len(seen)]
        





        # pairs = 0
        # remaining = 0

        # for i in set(nums):
        #     count = nums.count(i)

        #     pairs += count // 2
        #     remaining += count % 2
        
        # return [pairs,remaining]