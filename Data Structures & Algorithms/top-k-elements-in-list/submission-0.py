class Solution:
    
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        
        def _get_frequency(x):
            return counts[x]
        

        for num in nums: 
            if num in counts:
                counts[num] +=1 
                continue
            
            counts[num] = 1 
        
        sorted_nums_by_counts = sorted(counts.keys(), key=_get_frequency, reverse=True)
        print(sorted_nums_by_counts)

        return sorted_nums_by_counts[:k]
        
        
        
        print(counts)