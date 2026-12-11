#binary search tree  using Link list Implimentation
class Node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None


class BST:
    cnt=0
    bnt=0
    def __init__(self):
        self.root=None