class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        i,j = m-1, n-1
        insert = m+n-1

        while j>=0 and i>=0:

            if nums1[i] >= nums2[j]:
                nums1[insert] = nums1[i]
                i-=1
            
            elif nums1[i] < nums2[j]:
                nums1[insert] = nums2[j]
                j-=1
            
            insert -= 1

        while j>=0:
            nums1[insert] = nums2[j]
            insert-=1
            j-=1

        





        