# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_idx = {val: i for i, val in enumerate(inorder)}

        def build(pre_left: int, pre_right: int, in_left: int, in_right: int) -> Optional[TreeNode]:
            if pre_left >= pre_right or in_left >= in_right:
                return None

            root_val = preorder[pre_left]
            root = TreeNode(root_val)

            mid = inorder_idx[root_val]
            left_size = mid - in_left

            root.left = build(pre_left + 1, pre_left + 1 + left_size, in_left, mid)
            root.right = build(pre_left + 1 + left_size, pre_right, mid + 1, in_right)

            return root

        return build(0, len(preorder), 0, len(inorder))