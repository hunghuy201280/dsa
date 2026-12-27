# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        return self.reverseRecursively(head,None)

    def reverseIteratively(self, head: ListNode | None) -> ListNode | None:
        """
        1 2 3 4 5
        """
        newHead=None
        cur=head
        while cur!=None:
            if newHead is None:
                newHead=ListNode(cur.val,None)
            else:
                newNode=ListNode(cur.val,newHead)
                newHead=newNode
            cur=cur.next
        return newHead

    def reverseRecursively(self, head: ListNode | None,newHead:ListNode) -> ListNode | None:
        if head is None:
            return newHead
        newNode=ListNode(head.val,newHead)
        newHead=newNode
        return self.reverseRecursively(head.next,newHead)


if __name__ == "__main__":
    s = Solution()
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    node = s.reverseList(head)
    result = []
    while node:
        result.append(node.val)
        node = node.next
    print(result)  # [5, 4, 3, 2, 1]
