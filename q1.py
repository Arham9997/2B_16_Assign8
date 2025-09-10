class Solution:
    def in_order(self, root, arr):
        if not root:
            return
        self.in_order(root.left, arr)
        arr.append(root.data)
        self.in_order(root.right, arr)
        return arr
    def inOrder(self,root):
        arr = self.in_order(root, [])
        return arr
