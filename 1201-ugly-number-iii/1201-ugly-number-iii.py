from math import lcm

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        left = 1
        right = min(a, b, c) * n

        while left < right:
            mid = (left + right) // 2
            count = (
                mid // a + mid // b + mid // c
                - mid // ab - mid // ac - mid // bc
                + mid // abc
            )
            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left