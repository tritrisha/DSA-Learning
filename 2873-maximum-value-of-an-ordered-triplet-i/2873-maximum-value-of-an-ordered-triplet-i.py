class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        n=len(nums)
        nums=[0]+nums+[0]
        p3=[0]*n
        for j in range(1, n):
            print(max(nums[:j]))
            p3[j]=(max(nums[:j])- nums[j])* max(nums[j+1:])

        return max(p3)


        




        
        