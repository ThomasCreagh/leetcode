# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def get_index_list(self, root: Optional[TreeNode], index: int = 0) -> List[int]:
        if root == None:
            return
        left = self.get_index_list(root.left, index+1)
        right = self.get_index_list(root.right, index+1)
        
        left = [] if left == None else left
        right = [] if right == None else right
        
        return [(index, root.val)] + left + right
        
    def largestValues(self, root: Optional[TreeNode]) -> List[int]:
        if root == None:
            return []
        
        indexed_tree = self.get_index_list(root)
        
        layers = []
        for v in indexed_tree:
            if len(layers) < v[0] + 1:
                layers.append([v[1]])
            else:
                layers[v[0]].append(v[1])
        
        return [max(l) for l in layers]
