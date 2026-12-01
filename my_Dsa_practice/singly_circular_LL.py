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

    def insert(self,new_node,pos):
        if pos==1:
            temp=self.head
            while temp.next!= self.head:#finding last node for add last node.next= self .head
                temp=temp.next
            new_node.next=self.head
            self.head=new_node
            temp.next=self.head
        else:
            p=0
            temp=self.head
            while p!=pos-2 and temp.next!=self.head:
                temp=temp.next
                p+=1

            new_node.next=temp.next
            temp.next=new_node


    def delete(self,val):
        temp=self.head
        prev=None
        if temp.data==val:
            while temp.next!=self.head:
                temp=temp.next
            self.head=self.head.next
            temp.next=self.head

        else:
            while temp.data!=val and temp:
                prev=temp
                temp=temp.next
                if temp==self.head:
                    print("therrr no value to delete")
                    return
            prev.next=temp.next
            temp=None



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
                    print()
                    break



s1=SLL()
s1.append(Node(40))
s1.append(Node(20))
s1.append(Node(10))
s1.insert(Node(88),3)
s1.print()
s1.delete(88)
#s1.delete(55)

s1.print()