# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        left_val = float('-inf')
        right_val = float('inf')

        if not root:
            return True 
        
        def dfs(root,left_val,right_val):

            if not root:
                return True 
            
            
            
            if root.val < right_val and root.val > left_val:
                return dfs(root.right, root.val, right_val) and dfs(root.left, left_val, root.val)
            else:
                return False
        
        return dfs(root,left_val,right_val)


        