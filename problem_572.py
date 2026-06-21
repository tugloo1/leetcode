from typing import Optional

from unittest import TestCase





class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self, level=0, prefix="Root: "):
        ret = " " * (level * 4) + prefix + str(self.val) + "\n"
        if self.left or self.right:
            if self.left:
                ret += self.left.__repr__(level + 1, prefix="L── ")
            else:
                ret += " " * ((level + 1) * 4) + "L── None\n"
            if self.right:
                ret += self.right.__repr__(level + 1, prefix="R── ")
            else:
                ret += " " * ((level + 1) * 4) + "R── None\n"
        return ret



class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # Find subtree within in root.
        # Compare
        p_root = self.find_node_with_val(root, subRoot.val)
        if not p_root:
            return False
        return self.is_subtree(p_root, subRoot)

    def is_subtree(self, root: Optional[TreeNode], subroot: Optional[TreeNode]) -> bool:
        if not root and not subroot:
            return True
        if root.val != subroot.val:
            return False
        return self.is_subtree(root.left, subroot.left) and self.is_subtree(root.right, subroot.right)


    def find_node_with_val(self, root: TreeNode, val) -> Optional[TreeNode]:
        if not root:
            return None
        if root.val == val:
            return root
        else:
            found1 = self.find_node_with_val(root.left, val)
            if found1: return found1
            found2 = self.find_node_with_val(root.right, val)


from collections import deque

def list_to_bst(values: list) -> TreeNode:
    if not values:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        # Left child
        if i < len(values):
            if values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1

        # Right child
        if i < len(values):
            if values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1

    return root


if __name__ == '__main__':
    a = [3, 4, 5, 1, 2]
    root = list_to_bst(a)
    b = [4,1,2]
    subroot = list_to_bst(b)

    b = [3,4,5,1,2,None,null,null,null,0]
    s = Solution()
    print(s.isSubtree(root, subroot))
