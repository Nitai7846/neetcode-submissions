class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        n = len(nums)
        mpp = {}
        count = [[] for _ in range(n+1)]
        ans = []

        for i in range(0, n):
            mpp[nums[i]] = mpp.get(nums[i], 0) + 1
        
        for key, value in mpp.items():
            count[value].append(key)

        for i in range(n, 0, -1):
            for num in count[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans 
                           
            

        