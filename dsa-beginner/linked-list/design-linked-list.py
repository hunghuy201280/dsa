class Node:
    def __init__(self, val: int):
        self.val = val
        self.prev = None
        self.next = None


class MyLinkedList:
    head: Node | None
    tail: Node | None
    length: int

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def getNodeAt(self, index: int) -> Node | None:
        if index < 0 or index >= self.length:
            return None
        i = 0

        if index < self.length // 2:
            current = self.head
            while current:
                if i == index:
                    return current
                i += 1
                current = current.next
        else:
            current = self.tail
            i = self.length - 1
            while current:
                if i == index:
                    return current
                i -= 1
                current = current.prev
        return None

    def get(self, index: int) -> int:
        res = self.getNodeAt(index)
        if res:
            return res.val
        return -1

    def addAtHead(self, val: int) -> None:
        newNode = Node(val)
        newNode.next = self.head
        if self.head:
            self.head.prev = newNode
        self.head = newNode
        if self.tail is None:
            self.tail = newNode

        self.length += 1

    def addAtTail(self, val: int) -> None:
        newNode = Node(val)
        newNode.prev = self.tail
        if self.tail is not None:
            self.tail.next = newNode
        self.tail = newNode
        self.length += 1
        if self.head is None:
            self.head = newNode

    def addAtIndex(self, index: int, val: int) -> None:
        if index==self.length:
            self.addAtTail(val)
            return None
        cur = self.getNodeAt(index)
        if cur is None:
            return None
        prev = cur.prev
        newNode = Node(val)
        if prev:
            prev.next = newNode
        newNode.next = cur
        newNode.prev = prev
        cur.prev = newNode
        if index==0:
            self.head=newNode
        self.length += 1

    def deleteAtIndex(self, index: int) -> None:
        cur = self.getNodeAt(index)
        if cur is None:
            return None
        if cur.prev is None:
            self.head=self.head.next
        if cur.next is None:
            self.tail=self.tail.prev
        prev = cur.prev
        next = cur.next
        if prev:
            prev.next = cur.next
        if next:
            next.prev = cur.prev
        self.length -= 1

    def print(self):
        node = self.head
        res = ""
        while node:
            res += str(node.val) + " "
            node = node.next

        print(res)


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)


def main() -> None:
    linked_list = MyLinkedList()
    linked_list.addAtHead(1)
    linked_list.addAtTail(3)
    linked_list.addAtIndex(1, 2)
    print(linked_list.get(1))  # 2
    linked_list.deleteAtIndex(1)
    print(linked_list.get(1))  # 3


if __name__ == "__main__":
    main()
