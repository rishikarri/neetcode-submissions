class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # define a set that has every character in our substring
        left = 0 
        right = 0
        char_set = set()
        result = 0 


        for right in range(len(s)):            
            while s[right] in char_set:
                char_set.remove(s[left])
                left +=1 
            char_set.add(s[right])
            print('charset', list(dict.fromkeys(char_set)))

            result = max(result, len(char_set))
        return result
        # print(char)

# set -> 
#   l
# pwwkew
#    r