class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        need_a_number = {

        }

        for i, num in enumerate(nums):
            print(i, num)
            diff = target - num 

            if diff in need_a_number:
                return [need_a_number[diff], i]
            
            need_a_number[num] = i