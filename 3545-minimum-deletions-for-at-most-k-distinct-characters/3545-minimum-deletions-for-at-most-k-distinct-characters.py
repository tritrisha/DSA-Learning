class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        p={}
        for i in s:
            if i not in p:
                p[i]=0
            p[i]+=1

        if len(p)<=k:
            return 0
        x=[]
        for i in p:
            x.append(p[i])

        diff=len(p)-k
        x.sort()
        return sum(x[:diff])
        
        
        