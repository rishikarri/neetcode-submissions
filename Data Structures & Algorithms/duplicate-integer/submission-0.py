class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dup_detect = set()

        for num in nums:
            if num in dup_detect:
                return True
            dup_detect.add(num)
        
        return False