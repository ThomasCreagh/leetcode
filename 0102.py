# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def levelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if not root:
            return []
        def trav(root, a=[], level=0):
            if not root:
                return 
            if len(a) < level +1:
                a.append([root.val])
            else:
                a[level].append(root.val)
            trav(root.left, a, level+1)
            trav(root.right, a, level+1)
            return a
        
        return trav(root)
            
        
