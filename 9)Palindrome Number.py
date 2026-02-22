class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        a=x
        n=str(x)
        l=len(n)
        sum=0
        for i in range(0,l):
            mod=x%10
            sum=(sum*10)+mod
            x=x//10
        if(a==sum):
            return True
        else:
            return False