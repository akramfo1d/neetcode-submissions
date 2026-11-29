class Solution:
    def getSum(self, a: int, b: int) -> int:
        # 32-bit hexadecimal mask to handle Python's arbitrary-precision integers
        mask = 0xFFFFFFFF
        
        while (b & mask) > 0:
            # Carry holds the common set bits of a and b
            carry = (a & b) << 1
            # Sum of bits of a and b where at least one of the bits is not set
            a = a ^ b
            b = carry
            
        # If the 32nd bit (sign bit) is 1, the number is negative in 32-bit two's complement
        return (a & mask) if b > 0 else a
