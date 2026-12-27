class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        mpp_s = {}
        mpp_t = {}

        if len(s) != len(t):
            return False

        for i in range(0, len(s)):
            mpp_s[s[i]] = mpp_s.get(s[i], 0) + 1
        
        for i in range(0, len(t)):
            mpp_t[t[i]] = mpp_t.get(t[i], 0) + 1

        if mpp_s == mpp_t:
            return True 
        
        else:
            return False