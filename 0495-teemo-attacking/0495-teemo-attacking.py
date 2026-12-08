class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        total = 0
        for i in range(len(timeSeries) -1):
            diff = timeSeries[i+1] - timeSeries[i]
            if diff < duration:
                total += diff
            else:
                total += duration
        return total + duration