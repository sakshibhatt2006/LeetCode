# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        slow=head
        fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        prev=None
        curr=slow
        while curr:
            rem=curr.next
            curr.next=prev
            prev=curr
            curr=rem
        i=head
        j=prev
        while j:
            if i.val!=j.val:
                return False
            i=i.next
            j=j.next
        return True
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        