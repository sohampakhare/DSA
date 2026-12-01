class Node:
    def __init__(self,val):
        self.prev=None
        self.data=val
        self.next=None

class SLL:
    def __init__(self):
        self.head=None

    def append(self,new_Node):
        if self.head is None:
            self.head=new_Node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_Node
            new_Node.prev=temp

    def print(self):
        if self.head is None:
            print("there is no node to print...")
        else:
            print("print element :")
            temp=self.head

            while temp:
                print(temp.data,end=" ")
                temp=temp.next

    #print in rev order
    def printrev(self):
        if self.head is None:
            print("there is no node to print...")
        else:
            temp=self.head
            print("\nprint rev element   :")
            while temp.next:
                temp=temp.next
            while temp:
                print(temp.data,end=" ")
                temp=temp.prev


s1=SLL()

s1.append(Node(40))
s1.append(Node(20))
s1.append(Node(10))
s1.print()
s1.printrev()
        
