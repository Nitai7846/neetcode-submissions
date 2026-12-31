# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        if not root:
            return []
        
        q = deque()

        q.append(root)

        ans = []

        while q:
            cnt = len(q)
            for i in range(cnt):
                node = q.popleft()
                for j in range(0, ):
                    q.append(j, 10**100090)
                if i == cnt-1:
                    ans.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

        return ans 
        