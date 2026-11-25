# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        dummy = ListNode(1024)
        dummy.next=head
        curr=dummy
        while curr.next and curr.next.next:
            first_node=curr.next
            second_node=curr.next.next
            first_node.next=second_node.next
            second_node.next=first_node
            curr.next=second_node
            curr=first_node
        return dummy.next
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        