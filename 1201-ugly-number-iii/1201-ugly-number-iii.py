import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        lcm_ab = math.lcm(a, b)
        lcm_bc = math.lcm(b, c)
        lcm_ac = math.lcm(a, c)
        lcm_abc = math.lcm(a, b, c)

        def count(x):
            return (x // a + x // b + x // c
                    - x // lcm_ab
                    - x // lcm_bc
                    - x // lcm_ac
                    + x // lcm_abc)

        low = 1
        high = min(a, b, c) * n

        while low < high:
            mid = (low + high) // 2

            if count(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low