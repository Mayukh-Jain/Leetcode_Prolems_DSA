class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n=len(arr)
        stack=[]
        nsl=[]
        nsr=[]
        res=0
        for i,v in enumerate(arr):
            if not stack:
                nsl.append(-1)
            else:
                while stack and arr[stack[-1]]>=v:
                    stack.pop()
                nsl.append(-1 if not stack else stack[-1])
            stack.append(i)
        stack=[]
        for i in range(n-1,-1,-1):
            if not stack: nsr.append(n)
            else:
                while stack and arr[stack[-1]]>arr[i]:
                    stack.pop()
                nsr.append(n if not stack else stack[-1])
            stack.append(i)
        nsr=nsr[::-1]
        MOD = 10**9 + 7
        for i in range(n):
            res = (res + arr[i] * (i - nsl[i]) * (nsr[i] - i)) % MOD
        return res