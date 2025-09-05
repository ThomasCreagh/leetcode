# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def get_layer_min_max(root, p_num=0, layer=0, layer_array=[]):
            if not root:
                return
            
            if len(layer_array) <= layer:
                layer_array.append((p_num, p_num))
            else:
                layer_array[layer] = (
                    min(layer_array[layer][0], p_num),
                    max(layer_array[layer][1], p_num)
                )
            
            get_layer_min_max(root.left, p_num*2, layer+1, layer_array)
            get_layer_min_max(root.right, (p_num*2)+1, layer+1, layer_array)
                
            return layer_array
        
        return max(i[1] - i[0] + 1 for i in get_layer_min_max(root))
        
