class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        if n == 0:
            return True

        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
            else:
                break

        if pref[n - 1] < m:
            return True

        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        for i in range(n):
            left_idx = -1 if i == 0 else pref[i - 1]
            right_idx = m if i == n - 1 else suff[i + 1]

            if left_idx + 1 < right_idx:
                return True

        return False