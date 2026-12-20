class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        n = len(s)
        max_len = 0
        i = 0 
        count = {} 

        for j in range(0, n):

            count[s[j]] = count.get(s[j], 0) + 1 

            while (j-i+1) - max(count.values()) > k:
                count[s[i]] -= 1
                i+=1
            
            max_len = max(max_len, j-i+1)

        return max_len      
            


            


        
        