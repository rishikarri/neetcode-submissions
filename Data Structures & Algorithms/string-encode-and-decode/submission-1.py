class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_strs_arr = []
        for s in strs:
            encoded_strs_arr.append(f"{len(s)}#{s}")
        
        print('encoded_strs_arr', "".join(encoded_strs_arr))
        return "".join(encoded_strs_arr)

    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0
        while i < len(s):
            # find length of string
            j=i
            while s[j] != "#":
                j += 1
            
            string_length = int(s[i:j])
            start = j + 1
            end = start + string_length
            strs.append(s[start:end])

            i = end
        
        return strs
        



            
            
