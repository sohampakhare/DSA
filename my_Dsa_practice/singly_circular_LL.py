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
            new_node.next=self.head
        else:
            temp=self.head
            while(temp.next != self.head):
                temp=temp.next
            temp.next=new_node
            new_node.next=self.head

    def print(self):
        if self.head is None:
            print("tjere is no node to print")
            return
        else:
            temp=self.head
            print("elements : ")
            while temp:
                print(temp.data,end=" ")
                temp=temp.next
                if temp==self.head:
                    break
                


s1=SLL()
s1.append(Node(40))
s1.append(Node(20))
s1.append(Node(10))

s1.print()