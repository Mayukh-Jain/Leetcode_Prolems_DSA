class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        f=Counter(bulbs)
        res=[]
        for key, val in f.items():
            if val%2!=0:
                res.append(key)
        return sorted(res)