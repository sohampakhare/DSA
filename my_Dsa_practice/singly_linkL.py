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

    def insert(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
        else:
            p=1
            temp=self.head
            while p!=pos-1:
                temp=temp.next
                p+=1
            new_node.next=temp.next
            temp.next=new_node
        

    def print(self):
        if self.head is None:
            print("there no node ton print")
            return
        
        temp=self.head
        print("Sll Data : ")
        while temp:
            print(temp.data,end=" ")
            temp=temp.next

    def delete(self,val):
        temp=self.head
        prev=None
        if temp.data ==val:
            self.head=self.head.next
        else:
            while temp.data !=val and temp:
                prev=temp
                temp=temp.next
                if temp==None:
                    print("there is no node present to delete")
                    return
            prev.next=temp.next
            temp=None
            
# reverse the Link List
    def rev(self):
        curr=self.head
        prev=None
        while(curr):
            nextnode=curr.next
            curr.next=prev
            prev=curr
            curr=nextnode
        self.head=prev
            

    def find_mid(self):#finsd delete and delete
        temp=temp1=self.head
        while temp1 and temp1.next:
            prev=temp
            temp=temp.next
            temp1=temp.next.next
        print("middle Node ",temp.data)
        prev.next=temp.next
        temp=None

    def fl_del(self):

        self.head=self.head.next
        print("first nodde delete")
        temp=self.head
        while temp.next:
            prev=temp
            temp=temp.next

        prev.next=None
        temp=None
        print("Last nodde delete")


        
s1=SLL()
s1.append(Node(40))
s1.append(Node(20))
s1.append(Node(10))
s1.insert(Node(5),2)
s1.insert(Node(80),4)
        
s1.print()
s1.delete(20)
s1.print()
s1.delete(55)
s1.rev()
s1.print()