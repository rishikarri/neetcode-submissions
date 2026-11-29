class Solution:

    def reverseBits(self, n: int) -> int:
        result = 0 
        counter = 0 
        bit_index = 0

        while bit_index < 32:
            
            # 0000101
            right_bit = (n >> bit_index) & 1            
            print(right_bit, 'right_bit')
            if right_bit == 1: 
                stamp = right_bit << (31 - bit_index)
                result = result | stamp
            bit_index += 1
            
        
        return result
        print('result', result)
        
        