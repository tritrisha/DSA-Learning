class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n==0:
            return True
        k=len(flowerbed)
        flowerbed=[0]+flowerbed+[0]
        for i in range(1, k+1):
            if flowerbed[i-1]==0 and flowerbed[i+1]==0 and flowerbed[i]!=1:
                flowerbed[i]=1
                n-=1
                if n<=0:
                    return True

        return False

            


        