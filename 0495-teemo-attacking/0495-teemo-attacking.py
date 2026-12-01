class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        res = 0
        for i in range(len(timeSeries)):
            if i!=0 and (timeSeries[i-1] + duration) > timeSeries[i]:
                res = res  + (timeSeries[i] - timeSeries[i-1])-duration
            res = res+ duration

        return res
        

        