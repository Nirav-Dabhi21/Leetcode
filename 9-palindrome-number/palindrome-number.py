class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        rev=0
        ori=x
        while ori>0:
            temp=ori%10
            rev=(rev*10)+temp
            ori//=10
        return rev==x