class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        n = len(s)
        
        for w in words:
            if not s.startswith(w, idx):
                return False
            idx += len(w)
            if idx == n:
                return True
                
        return False