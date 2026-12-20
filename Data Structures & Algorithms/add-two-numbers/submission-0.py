# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #so you could technically just add all the numbers in a new linked list or using the original list l1
        #the only thing is the carries.
        #you may need to make a new linked list at the end
        #well we usually add front to back anyways right

        dummy = ListNode()
        cur = dummy
        carry = 0

        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            #compute digits and carry
            total = v1 + v2 + carry
            carry = total // 10
            val = total % 10

            #append new node to result
            cur.next = ListNode(val)

            #advance pointers
            cur = cur.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next



