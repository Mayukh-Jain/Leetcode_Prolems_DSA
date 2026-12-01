class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        low, high = 1, min(a, b, c) * n

        while low < high:
            mid = (low + high) // 2
            count = (
                mid // a + mid // b + mid // c
                - mid // ab - mid // bc - mid // ac
                + mid // abc
            )
            if count < n:
                low = mid + 1
            else:
                high = mid

        return low