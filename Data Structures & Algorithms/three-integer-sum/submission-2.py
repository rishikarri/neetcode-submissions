class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        print(sorted_nums) 
        result = []
        for i in range(len(sorted_nums)): 
            if i > 0 and sorted_nums[i] == sorted_nums[i-1]:
                continue
            i_num = sorted_nums[i]
            left = i + 1
            right = len(sorted_nums) - 1

            while left < right: 
                left_num = sorted_nums[left]
                right_num = sorted_nums[right]
                current_sum = i_num + left_num + right_num
                if current_sum == 0:
                    result.append([i_num, left_num, right_num])
                    left += 1
                    right -= 1
                    while left < right and (sorted_nums[left] == sorted_nums[left - 1]):
                        left += 1                        
                    while left < right and (sorted_nums[right] == sorted_nums[right + 1]):
                        right -= 1                        
                if current_sum < 0: 
                    left += 1 
                if current_sum > 0: 
                    right -= 1
        return result

        