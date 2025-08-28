from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        que = deque([(root.left, root.right)])
        while que:
            l, r = que.popleft()
            if not l and not r:
                continue
            if not l or not r or l.val != r.val:
                return False
            que.append((l.right, r.left))
            que.append((l.left, r.right))
        return True
        
