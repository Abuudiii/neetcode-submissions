class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0

        for i in range(32):
            bit = (n >> i) & 1
            print(bit)
            res = (res << 1) | bit
                
        return res