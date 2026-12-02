class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Stack:
    def __init__(self):
        self.top is None

    def isempty(self):
        return self.top is None

    def push(self,new_node):
        if self.top ==None:
            self.top=new_node
            return
        new_node.next=self.top
        self.top=new_node


    




s1=Stack()