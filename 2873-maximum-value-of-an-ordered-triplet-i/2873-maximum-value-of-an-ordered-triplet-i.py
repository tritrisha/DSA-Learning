class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        n=len(nums)
        mx=0
        for j in range(1, n-1):
            mx=max(mx, (max(nums[:j])-nums[j]) * max(nums[j+1:]))

        return mx




        




        
        