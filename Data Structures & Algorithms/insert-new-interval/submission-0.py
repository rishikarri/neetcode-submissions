from typing import List



# 1, 3
# 2, 5
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = [] 

        for i in range(len(intervals)):
            current_interval = intervals[i]
            # endpoint of new interval is smaller than start point of current interval
            # so we can just insert the new interval here, add the rest of the intervalas to the end and return
            if newInterval[1] < current_interval[0]:
                result.append(newInterval)
                return result + intervals[i:]
            # start point of new interval is bigger than endpoint of current interval
            # append the current interval and go to next iteration
            if newInterval[0] > current_interval[1]:
                result.append(current_interval)
                continue

            # at this point we know we have overlap - example: 5 is not less than 1, 2 is not greater than 3
            # rewrite the new interval to include the overlap 
            newInterval = [min(current_interval[0], newInterval[0]), max(current_interval[1], newInterval[1])]
        result.append(newInterval)
        return result



                

        

intervals = [[1,3],[4,6]]
newInterval = [2,5]

insert_result = Solution().insert(intervals, newInterval)
print("HI")
