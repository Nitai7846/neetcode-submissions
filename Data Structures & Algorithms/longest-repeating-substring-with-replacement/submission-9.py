class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        n = len(s)
        i = 0 
        cnt = {}
        res = 0 

        for j in range(0, n):

            cnt[s[j]] = cnt.get(s[j], 0) + 1

            while (j-i+1) - max(cnt.values()) > k:

                cnt[s[i]] -= 1
                i+=1
            
            res = max(res, j-i+1)
        
        return res 
        