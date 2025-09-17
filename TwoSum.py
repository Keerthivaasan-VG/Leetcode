class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        numms=[]
        for i,j in enumerate(nums):
            for k,l in enumerate(nums):
                if i!=k and j+l == target:
                    numms.append(i)
                    numms.append(k)
                    return numms
        
ob=Solution()
print(ob.twoSum([2,7,11,15],9))
