class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        if len(nums) == 2:
            if nums[0] > nums[1]:
                return nums[1]
            return nums[0]
        #        0  1  2  3  4  5
        # nums = 3, 4, 5, 6, 1, 2
        #        l     m        r
        #              l  m     r
        #                    l  r

        # nums=[3,4,5,6,1,2]
        #       l   m     r
                    #   l

        # nums=[2,3,1]
        #       l m r
        #         l r
        #         l/m r

        # nums = [3, 1, 2]
        #         l  m  r
        #         

        #          0  1  2  3  4
        # nums = [ 2, 3, 4, 5, 1 ]
        #          l     m     r
        #                  l&m  r
        #                       l

        # nums = [1, 2, 3]
        #         l  m  r
        #         l  r   
                  #m                 
        left = 0 
        right = len(nums) - 1 

        while left <= right:
            middle = (left + right) // 2

            if middle == 0:
                return nums[middle]

            if nums[middle - 1] > nums[middle]:
                # we found the minimum
                return nums[middle] 
            
            if nums[middle] > nums[right]:
                # we know the minimum is to the right
                left = middle + 1
            else:
                right = middle
        


