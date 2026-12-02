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

    def pop(self):
        
        self.top=self.top.next


    def print(self):
        temp=self.top
        if self.top ==None:
            print("\nno data for print")
            return
        print(" \nprint element")
        while temp:
            print(temp.data,end=" ")
            temp=temp.next


    def rev(self):
        temp=self.top
        while temp:
            s1.push(Node(temp.data))
            temp=temp.next
        s1.print()

    def reverseString(self,string): 
        temp=Stack() 
 
        for x in string: 
            temp.push(Node(x)) 
 
        print("Reverse strin" ,end=" ")    
        while not temp.isempty():             
            print(temp.pop(),end=" ")         

       


    




st=Stack()
s1=Stack()

st.push(Node(10))
st.push(Node(20))
st.push(Node(30))
st.push(Node(41))
st.push(Node(50))
st.push(Node(10))
st.print()
st.pop()
st.print()
st.rev()
st.reverseString("soham")
