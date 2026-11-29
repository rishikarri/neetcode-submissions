class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # [1, 2, 3]
        n = len(nums) # 3
        res = n      # 3
        
        for i in range(n): # i is 0, i is 1, i is 2
            res ^= i      # 0 ^= 3 --> 3, 2 ^ 1 - > 3, 2 ^ 1 = 3,
            res ^= nums[i] # 3 ^ 1 --> 2, 3 ^ 2 -> 1, 3 ^ 3 = 0 

        return res         # Line 6
        