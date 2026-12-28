class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range(0,len(nums)):
            for j in range(len(nums)):
                current = nums[i]
                checking = nums[j]
                if i == j :
                    continue
                sums = current + checking
                if sums == target:
                    return [i, j]
                
                
        