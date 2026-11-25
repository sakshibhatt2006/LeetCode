# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def isPalindrome(self, head):
        previous=None
        current=head
        while current:
            current.previous=previous
            previous=current
            current=current.next
        left=previous
        right=head
        while left and right:
            if left.val!=right.val:
                return False
            left=left.previous
            right=right.next
        return True
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        