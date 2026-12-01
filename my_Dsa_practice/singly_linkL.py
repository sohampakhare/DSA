class Node:
    def __init__(self,val):
        self.data=val
        self.next=None
class SLL:
    def __init__(self):
        self.head=None

    def append(self,new_node):
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node

    def insert(self,new_node):
        pass

    def print(self):
        if self.head is None:
            print("there no node ton print")
            return
        
        temp=self.head
        print("Sll Data : ")
        while temp:
            print(temp.data,end=" ")
            temp=temp.next

s1=SLL()
s1.append(Node(40))
s1.append(Node(20))
s1.append(Node(10))
        
s1.print()