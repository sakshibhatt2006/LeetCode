# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        if head is None or head.next is None:
            return head
        count=1
        curr=head
        while curr.next:
            curr=curr.next
            count+=1
        curr.next=head
        new_tail=head
        k=k%count
        for _ in range(count-k-1):
            new_tail=new_tail.next
        new_head=new_tail.next
        new_tail.next=None
        return new_head









        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        