class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Stack:
    def __init__(self):
        self.top =None

    def isempty(self):
       return self.top is None

    def push(self,new_node):
        if self.top ==None:
            self.top=new_node
            return
        new_node.next=self.top
        self.top=new_node


    def print(self):
        temp=self.top
        if self.top ==None:
            print("no data for print")
            return
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        


    




st=Stack()

st.push(Node(10))
st.push(Node(20))
st.push(Node(30))
st.push(Node(41))
st.push(Node(50))
st.push(Node(10))
st.print()