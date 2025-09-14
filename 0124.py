from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        def rev_bfs(root):
            q = deque([root])
            visited = set()
            res = []
            while q:
                size = len(q)
                level = []
                for _ in range(size):
                    node = q.popleft()
                    level.append(node)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
                res.append(level)
            return res[::-1]
        
        bfs_list = rev_bfs(root)
        max_sum = float('-inf')
        for layer in bfs_list:
            for node in layer:
                left = node.left.val if node.left else 0
                right = node.right.val if node.right else 0
                max_child = max(left, right)
                max_sum = max(max_sum, node.val + left + right, node.val + left, node.val + right, node.val)
                node.val = max(node.val + max_child, node.val)

        return max_sum
        
