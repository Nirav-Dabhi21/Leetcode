class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        a=len(nums)
        b=[]
        check=0
        for i in range(a):
            diff=target-nums[i]
            j=0
            while j<a:
                if nums[j]==diff and j!=i:
                    b.append(i)
                    b.append(j)
                    check=1
                j+=1
            if check==1:
                break
        return b