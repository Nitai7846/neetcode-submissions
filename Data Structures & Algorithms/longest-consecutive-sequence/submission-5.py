class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        n = len(nums)
        seen = set(nums)
        max_len = 0 
        
        for i in range(0, n):

            if nums[i] - 1  not in seen:
                cur_len = 1 
                while nums[i] + cur_len in seen:
                    cur_len +=1 
            
                max_len = max(cur_len, max_len)
        
        return max_len










        