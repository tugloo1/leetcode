# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def maxDepth(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        if root is None:
            return 0
        depth = 1
        current_layer = [root]
        next_layer = []

        while current_layer:
            for node in current_layer:
                if node.right:
                    next_layer.append(node.right)
                if node.left:
                    next_layer.append(node.left)
            if not next_layer:
                break
            current_layer = next_layer
            next_layer = []
            depth += 1
        return depth

    def max_depth_dfs(self, root: TreeNode | None) -> int:
        if not root: return 0
        stack = [root]
        max_depth = 1

        def dfs():
            nonlocal max_depth
            max_depth = max(max_depth, len(stack))
            top = stack[-1]
            left, right = top.left, top.right
            if left:
                stack.append(left)
                dfs()
                stack.pop()
            if right:
                stack.append(right)
                dfs()
                stack.pop()
        dfs()
        return max_depth

