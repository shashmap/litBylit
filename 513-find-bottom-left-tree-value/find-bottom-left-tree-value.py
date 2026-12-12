# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def findBottomLeftValue(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        from collections import deque
        q=deque([root])
        ans=0
        while q:
            node=q.popleft()
            ans=node.val

            if node.right:
                q.append(node.right)
            if node.left:
                q.append(node.left)
        return ans