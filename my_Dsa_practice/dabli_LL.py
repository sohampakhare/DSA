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

    def insert(self,new_node,pos):
        temp=self.head
        if pos==1:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node
            return
        else:
            p=1
            while(p!=pos-1 and temp.next):
                temp=temp.next
                p+=1
            if temp.next:#for last position

                temp.next.prev=new_node
            new_node.prev=temp
            new_node.next=temp.next
            temp.next=new_node

    def delete(self,val):
        temp=self.head
        if temp.data==val:
            self.head=self.head.next
            self.head.prev=None
        else:
            while temp.data!=val and temp:
                temp=temp.next
                if temp==None:
                    print("no node to delete")
                    return
            temp.prev.next=temp.next
            if temp.next:
                temp.next.prev=temp.prev
            temp=None
            print("value is deleted :-",val)

    def valoccur(self,val):
        temp=self.head
        c=0
        while temp:
            if temp.data==val:
                c+=1
            temp=temp.next
        print(f" \n{val} occurs in {c}timrs")


s1=SLL()

s1.append(Node(10))
s1.append(Node(40))
s1.append(Node(20))
s1.append(Node(10))
s1.insert(Node(88),5)
s1.append(Node(10))
s1.append(Node(10))
s1.insert(Node(11),1)
s1.delete(20)
s1.print()
s1.valoccur(10)
s1.printrev()
        
