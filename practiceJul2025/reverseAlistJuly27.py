
class MyNode:
	def __init__(self,data,next):
		self.data = data
		self.next = next


class MyLinkedList:
	def __init__(self,head):
		self.head = head

	def printList(self):
		curNode = self.head
		while curNode != None:
			print(f"{curNode.data}", end="")
			curNode = curNode.next
			if curNode is not None:
				print(" -> ", end="")
	def reverseList(self):
		if self.head is None:
			return self.head

		prevNode = None
		curNode = self.head
		while curNode is not None:
			nextNode = curNode.next
			curNode.next = prevNode
			prevNode = curNode
			curNode = nextNode

		self.head = prevNode
		return self.head

	def reverseListRec(self, tCurNode):
		if(tCurNode is None):
			return tCurNode

		tNextNode = tCurNode.next
		if tNextNode is None:
			self.head = tCurNode
			return tCurNode

		newHead = self.reverseListRec(tNextNode)
		tCurNode.next = None
		tNextNode.next = tCurNode

		return newHead


if __name__ == "__main__":
    m4 = MyNode(4,None)
    m3 = MyNode(3,m4)
    m2 = MyNode(2,m3)
    m1 = MyNode(1,m2)

    mList = MyLinkedList(m1)
    mList.printList()

    mList.reverseListRec(mList.head)
    print("")
    mList.printList()