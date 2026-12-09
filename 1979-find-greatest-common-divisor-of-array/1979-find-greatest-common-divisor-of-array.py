class Solution:
    def findGCD(self, nums: list[int]) -> int:
        smallest = min(nums)
        largest = max(nums)
        while largest % smallest != 0:
            largest,smallest = smallest,largest % smallest
             
        return smallest