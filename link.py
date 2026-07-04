class Node:
     def __init__(self,data):
         self.data= data
         self.next=None
class Train:
    def __init__(self):
        self.eng = None
    def insert(self, data):
        n1 = Node(data)

        if self.eng == None:
            self.eng = n1
        else:
            nenu = self.eng
            while nenu.next != None:
                nenu = nenu.next
            nenu.next = n1
    def display(self):
        nenu = self.eng

        while nenu != None:
            print(nenu.data, end=" -> ")
            nenu = nenu.next
        print("None")
s = Train()
s.insert(16)
s.insert(20)
s.insert(21)

s.display()


        