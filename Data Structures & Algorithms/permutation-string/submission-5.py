class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        n1 = len(s1)
        n2 = len(s2)

        if n1>n2:
            return False 
        
        mpp1 = {}
        mpp2 = {}

        for i in range(n1):
            mpp1[s1[i]] = mpp1.get(s1[i], 0) + 1
            mpp2[s2[i]] = mpp2.get(s2[i], 0) + 1

        if mpp1 == mpp2:
            return True
        
        for j in range(n1, n2):

            mpp2[s2[j]] = mpp2.get(s2[j], 0) + 1
            
            left = s2[j-n1]
            mpp2[left] -= 1

            if mpp2[left] == 0:
                del mpp2[left]
            
            if mpp1 == mpp2:
                return True 
        
        return False 
    


        