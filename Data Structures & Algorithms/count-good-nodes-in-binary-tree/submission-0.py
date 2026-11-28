# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        result = 0
        current_max = -101

        def dfs(node,max_so_far):
            good_nodes = 0
            #empty edge case
            if not node:
                return 0
            #Comparison for node value
            if node.val >= max_so_far:
                good_nodes += 1
            max_so_far = max(max_so_far,node.val)
            good_nodes += dfs(node.left,max_so_far)
            good_nodes += dfs(node.right,max_so_far)


            
            
            
            
            return good_nodes
        
        
        
        return dfs(root,-101)
            
            

            

