class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        
        n = len(words)
        mpp_order = {}
        ans = []

        len_order = len(order)
        for i in range(0, len_order):
            mpp_order[order[i]] = i 
        
        
        for i in range(n-1):

            word1 = words[i]
            if i+1<n:
                word2 = words[i+1]
            
            l,r = 0,0 
            while l<len(word1) and r<len(word2):

                if mpp_order[word1[l]] < mpp_order[word2[r]]:
                    break
                elif mpp_order[word1[l]] > mpp_order[word2[r]]:
                    return False 
                else:
                    l+=1
                    r+=1
            
            if r == len(word2) and l < len(word1):
                return False


             
        
        return True
            
    


