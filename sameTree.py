class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
    
    def __repr__(self):
        return f'Node: {self.val}'
    
    def isSameTrees(self, p, q):
        if p is None and q is None:
            return True
        
        if p is None or q is None or p.val != q.val:
            return False
        
        return self.isSameTrees(p.left, q.left) and self.isSameTrees(p.right, q.right)
