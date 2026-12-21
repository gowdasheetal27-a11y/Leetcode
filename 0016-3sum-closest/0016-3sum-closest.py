class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        closest = nums[0] + nums[1] + nums[2]
        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]
                d1 = target - total
                d2 = target - closest
                if d1 < 0:
                    d1 = -d1
                if d2 < 0:
                    d2 = -d2
                if d1 < d2:
                    closest = total
                if total < target :
                    left += 1
                elif total > target:
                    right -= 1
                else:
                    return total
        return closest