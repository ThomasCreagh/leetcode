# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def invertTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: Optional[TreeNode]
        """
        def inv(root):
            if not root:
                return
            root.right, root.left = root.left, root.right 
            inv(root.right)
            inv(root.left)
        
        inv(root)

        return root
        
