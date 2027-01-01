class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        seen = set(nums)
        max_len = 0

        for num in seen:

            if num - 1 not in seen:
                cur_len = 1

                while num + cur_len in seen:
                    cur_len += 1

                max_len = max(max_len, cur_len)

        return max_len
      

            


        