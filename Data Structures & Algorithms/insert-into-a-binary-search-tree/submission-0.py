# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root: return TreeNode(val)
        # We want to explore the tree till we find a valid spot to put the value. We just check until the children are empty. 
        def rec(curr):
            if curr.val < val:
                # we explor right 
                if curr.right: rec(curr.right)
                else: curr.right = TreeNode(val)
            else:
                if curr.left: rec(curr.left)
                else: curr.left = TreeNode(val)
        rec(root)
        return root 