# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if (p.val > root.val and q.val > root.val):
            # the lcm is to the right of the root
            return self.lowestCommonAncestor(root.right, p, q)
        if (p.val < root.val and q.val < root.val):
            # the lcm is to the right of the root
            return self.lowestCommonAncestor(root.left, p, q)
        
        # We must be lowest common ancestor because one is to the right 
        # and one is to the left
        return root
