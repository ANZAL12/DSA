'''Given an integer array nums, 
find the subarray with the largest sum, and return its sum.'''

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
       curr=nums[0]
       maxsum=nums[0]
       for i in range(1,len(nums)):
            curr=max(nums[i],curr+nums[i])
            maxsum=max(maxsum,curr)
       return maxsum
    

    '''Time complexity: O(n)
    
    algorithm:kidanes algorithm
    
    The idea is to iterate through the array and keep track 
    of the current sum of the subarray. If the current sum becomes negative, 
    we reset it to zero. 
    We also keep track of the maximum sum encountered so far.
    This way, we can find the maximum subarray sum in a single pass through the array.
    '''