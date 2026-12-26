class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> list[int]:
        res = [0] * num_people
        i = 1
        while candies > 0:
            index = (i-1) % num_people
            give = min(candies,i)
            res[index] += give
            candies -= give
            i += 1
        return res
