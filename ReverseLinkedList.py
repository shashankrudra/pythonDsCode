class MyNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class MyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, tData):
        newNode = MyNode(tData)
        if not self.head:
            self.head = newNode

        curNode = self.head
        while(curNode.next != None):
            curNode = curNode.next

        curNode.next = newNode

    def reverse(self):
       if (not self.head) or (not self.head.next):
           return self.head

       curNode = self.head
       prevNode = None
       while not curNode:
          tNext = curNode.next
          curNode.next = None
          prevNode = curNode
          curNode = tNext

       self.head = prevNode

    def printList(self):
        dt = []
        curNode = self.head
        while not curNode:
            dt.append(curNode.data)
            curNode = curNode.next

        print(" -> ".join(map(str, dt)))


myList = MyLinkedList()
myList.append(10)
myList.append(20)
myList.append(30)
myList.append(40)


print("given list")
myList.printList()


print("reversed list")
myList.reverse()
myList.printList()






