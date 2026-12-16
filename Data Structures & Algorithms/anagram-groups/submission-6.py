class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        n = len(strs)
        mpp = {}
        ans = []

        for s in strs:
            count = [0]*26
            for c in s:
                count[ord(c) - ord('a')] += 1
        
            key = tuple(count)
            if key not in mpp:
                mpp[key] = []
            mpp[key].append(s)
        
        for key in mpp.keys():
            ans.append(mpp[key])
        
        return ans 
        