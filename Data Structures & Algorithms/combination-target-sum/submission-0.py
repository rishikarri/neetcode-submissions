class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def backtrack(remaining, stack, start_index): 
            if remaining == 0:
                result.append(list(stack))
                return
            
            if remaining < 0:
                # we went over
                return
            
            for i in  range(start_index, len(nums)):
                
                stack.append(nums[i])
                backtrack(remaining - nums[i], stack, i)
                stack.pop()
            
        
        backtrack(target, [], 0)

        return result

