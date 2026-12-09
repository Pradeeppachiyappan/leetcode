class Solution(object):
    def minMoves(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max=0

        for i in range(len(nums)):
            if nums[i]>max:
                max=nums[i]
        
        minMoves=0

        for i in range(len(nums)):
            minMoves+=(max-nums[i])
        
        return minMoves