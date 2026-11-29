class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        print(nums[left])
        print(nums[right])
        

        while left != right: 
            mid = (left + right) // 2 # calculate mid using floor
            if (nums[mid] > nums[right]):
                # we know that the pivot is to the right
                left = mid + 1
            else: 
                right = mid
            
        
        return nums[left]
        

        
        



