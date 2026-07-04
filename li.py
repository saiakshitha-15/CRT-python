# def remove_last(self):
#     if head == None:
#         print('no header')
#     elif head.next==None:
#         head = None
#     else:
#         tt = head
#         while tt.next!=None:
#             tt = tt.next
#         tt.next=None
#         tt = head
#         tt.next.next!=None
#         tt = tt.next
#     tt.next = None

# def remove_last(self):
#     if self.head is None:
#         print("No nodes")
#         return
#     elif self.head.next is None:
#         self.head = None
#         return
#     tt = self.head
#     while tt.next.next is not None:
#         tt = tt.next
#     tt.next = None


'''remove vowel and then print it in a list'''

class Node:
     def __init__(self,data):
        self.data= data
        self.next=None
s = input()
head = None
tail = None
for ch in s:
    if ch.lower() not in "aeiou":
        new = Node(ch)
        if head is None:
            head = new
            tail = new
        else:
            tail.next = new
            tail = new
temp = head
while temp:
    print(temp.data,end=" ")
    temp = temp.next

        
