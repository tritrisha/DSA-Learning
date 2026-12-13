class Solution:
    def replaceDigits(self, s: str) -> str:
        k=''
        for i in range(len(s)):
            if s[i].isdigit():
                print(chr(ord(s[i-1])+int(s[i])))
                k+=chr(ord(s[i-1])+int(s[i]))
            else:
                k+=s[i]

        return k


        



                
        