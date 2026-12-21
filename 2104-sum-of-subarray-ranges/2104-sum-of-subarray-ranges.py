class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n= len(nums)
        def ssmin():
            nsl=getnsl()
            nsr=getnsr()
            res=0
            for i in range(n):
                res+=(nums[i]*(i-nsl[i])*(nsr[i]-i))
            return res
        def ssmax():
            ngl=getngl()
            ngr=getngr()
            res=0
            for i in range(n):
                res+=(nums[i]*(i-ngl[i])*(ngr[i]-i))
            return res
        def getnsr():
            stack=[]
            res=[]
            for i in range(n-1,-1,-1):
                if not stack: res.append(n)
                else:
                    while stack and nums[stack[-1]]>nums[i]:
                        stack.pop()
                    res.append(n if not stack else stack[-1])
                stack.append(i)
            return res[::-1]
        def getnsl():
            stack=[]
            res=[]
            for i in range(n):
                if not stack: res.append(-1)
                else:
                    while stack and nums[stack[-1]]>=nums[i]:
                        stack.pop()
                    res.append(-1 if not stack else stack[-1])
                stack.append(i)
            return res
        def getngl():
            stack=[]
            res=[]
            for i in range(n):
                if not stack: res.append(-1)
                else:
                    while stack and nums[stack[-1]]<=nums[i]:
                        stack.pop()
                    res.append(-1 if not stack else stack[-1])
                stack.append(i)
            return res
        def getngr():
            stack=[]
            res=[]
            for i in range(n-1,-1,-1):
                if not stack: res.append(n)
                else:
                    while stack and nums[stack[-1]]<nums[i]:
                        stack.pop()
                    res.append(n if not stack else stack[-1])
                stack.append(i)
            return res[::-1]

        return ssmax()-ssmin()