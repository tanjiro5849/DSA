class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_path_sum(root):
    max_sum = [float('-inf')]

    def dfs(node):
        if not node:
            return 0
        left_g = max(dfs(node.left), 0)
        right_g = max(dfs(node.right), 0)
        max_sum[0] = max(max_sum[0], node.val + left_g + right_g)
        return node.val + max(left_g, right_g)

    dfs(root)
    return max_sum[0]

# Tree: [1, 2, 3]
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
print(max_path_sum(root))  # Output: 6

# Tree: [-10, 9, 20, null, null, 15, 7]
root = TreeNode(-10)
root.left = TreeNode(9)
root.right = TreeNode(20, TreeNode(15), TreeNode(7))
print(max_path_sum(root))  # Output: 42