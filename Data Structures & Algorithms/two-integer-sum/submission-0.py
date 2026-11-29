class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        for i in range(len(nums)):
            print(i)
            left = i 
            right = i + 1 

            while right < len(nums):
                print(left, right)
                current_sum = nums[left] + nums[right]
                if target == current_sum:
                    return [left, right]
                right += 1
                    
            
            