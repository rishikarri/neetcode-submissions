class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagram_map = defaultdict(list)

        for str in strs: 
            sorted_str = "".join(sorted(str))
            anagram_map[sorted_str].append(str)
        
        # print(anagram_map.values())
        return list(anagram_map.values())
        # print(anagram_map)
        
            