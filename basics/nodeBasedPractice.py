class node:
    def __init__(self, data):
        self.data = data
        self.next = None




class linkedNode:
    def __init__(self, tNode):
        self.head = tNode

    def appendNode(self, data):
        tNode = node(data)
        if(self.head is None):
            self.head = tNode
            return

        lastNode = self.head
        while lastNode.next is not None:
            lastNode = lastNode.next

        lastNode.next = tNode

    def printList(self):
        if self.head is None:
            print("Not initialized")
            return
        tNode = self.head
        while tNode is not None:
            print(tNode.data, end="->")
            tNode = tNode.next

#1 -> 2 -> null || cur 1 tNex 2 || 2.next = 1, 1.next = null || 2 -> 1 -> null
#1 -> 2 -> 3 -> null ||
    def reverseListIterative(self, tHead):
        prevNode = None
        currentNode = tHead

        while currentNode.next is not None:
            nextNode = currentNode.next
            currentNode.next = prevNode
            prevNode = currentNode
            currentNode = nextNode

        currentNode.next = prevNode
        return currentNode


    def reverseListRecursive(self, tCurNode):
        tNextNode = tCurNode.next
        if tCurNode is None or tNextNode is None:
            #if tCurNode is not None:
             #   self.head = tCurNode
            return tCurNode

        theNewHeadOfReversedList = self.reverseListRecursive(tNextNode)
        tCurNode.next = None
        tNextNode.next = tCurNode

        return theNewHeadOfReversedList

if __name__ == "__main__":
    tLinkedNode = linkedNode(None)
    tLinkedNode.appendNode(1)
    tLinkedNode.appendNode(2)
    tLinkedNode.appendNode(3)
    tLinkedNode.appendNode(4)
    tLinkedNode.printList()

    tLinkedNode.head = tLinkedNode.reverseListRecursive(tLinkedNode.head)
    print("")
    print("reversed list:")
    tLinkedNode.printList()

