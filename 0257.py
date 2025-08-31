# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def binaryTreePaths(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[str]
        """
        o = self.btp(root, [str(root.val)])
        return o

    def btp(self, root, a):
        if root.right and root.left:
            t = a[-1]
            a[-1] += "->" + str(root.left.val)
            self.btp(root.left, a)
            a.append(t + "->" + str(root.right.val))
            self.btp(root.right, a)
        elif root.right:
            a[-1] += "->" + str(root.right.val)
            self.btp(root.right, a)
        elif root.left:
            a[-1] += "->" + str(root.left.val)
            self.btp(root.left, a)
        return a




