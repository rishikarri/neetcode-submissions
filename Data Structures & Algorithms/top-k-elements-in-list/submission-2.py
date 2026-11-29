class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency_map = defaultdict(int) # default numbers will auto return 0 

        for num in nums: 
            frequency_map[num] += 1
        
        new_map = sorted(frequency_map, key=lambda x: frequency_map[x], reverse=True)
        return new_map[:k]
        