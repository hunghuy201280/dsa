# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        head=None
        res=None
        newNode=None
        while list1 or list2:
            if list1 and list2:
                if list1.val>list2.val:
                    newNode=ListNode(list2.val,None)
                    list2=list2.next
                else:
                    newNode=ListNode(list1.val,None)
                    list1=list1.next
            elif list1:
                newNode=list1
                list1=list1.next
            else:
                newNode=list2
                list2=list2.next
            if res:
                res.next=newNode
            res=newNode
            if not head:
                head=res
        return head


if __name__ == "__main__":
    s = Solution()
    list1 = ListNode(1, ListNode(2, ListNode(4)))
    list2 = ListNode(1, ListNode(3, ListNode(4)))
    node = s.mergeTwoLists(list1, list2)
    result = []
    while node:
        result.append(node.val)
        node = node.next
    print(result)  # [1, 1, 2, 3, 4, 4]
