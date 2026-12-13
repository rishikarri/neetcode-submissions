# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSameTree(root_node2, subRoot_node2) -> bool:
            if not root_node2 and not subRoot_node2:
                return True
            
            if (root_node2 and not subRoot_node2) or (not root_node2 and subRoot_node2):
                return False
            
            if root_node2.val != subRoot_node2.val:
                return False 

            return isSameTree(root_node2.left, subRoot_node2.left) and isSameTree(root_node2.right, subRoot_node2.right)
        def hasSubroot(root_node, subRoot_node):
            if not root_node and not subRoot_node:
                return True
            
            if (root_node and not subRoot_node) or (not root_node and subRoot_node):
                return False
            if (root_node.val == subRoot_node.val) and isSameTree(root_node, subRoot_node): 
                return True
            
            return hasSubroot(root_node.left, subRoot_node) or hasSubroot(root_node.right, subRoot_node)
        
        return hasSubroot(root, subRoot)
                 
