class Solution(object):
    def moveZeroes(self, nums):
       Write=0
       for read in range (len(nums)):
        if nums[read]!=0:
            nums[Write],nums[read]=nums[read],nums[Write]
            Write+=1

