# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        ordered_arr = []
        def store_in_order(root):
            if not root:
                return None
            
            store_in_order(root.left)

            ordered_arr.append(root.val)

            store_in_order(root.right)
        
        store_in_order(root)

        print(ordered_arr)
        return ordered_arr[k-1]