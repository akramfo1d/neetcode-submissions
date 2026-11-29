import math

class Solution:
    def reverse(self, x: int) -> int:
        MAX_INT = 2**31 - 1   # 2147483647
        MIN_INT = -2**31      # -2147483648
        
        res = 0
        while x:
            digit = int(math.fmod(x, 10))
            x = int(x / 10)
            
            if res > MAX_INT // 10 or (res == MAX_INT // 10 and digit > MAX_INT % 10):
                return 0
            
            # Use int(MIN_INT / 10) and fmod(MIN_INT, 10) to handle negative signs properly
            if res < int(MIN_INT / 10) or (res == int(MIN_INT / 10) and digit < int(math.fmod(MIN_INT, 10))):
                return 0
                
            res = res * 10 + digit
            
        return res
