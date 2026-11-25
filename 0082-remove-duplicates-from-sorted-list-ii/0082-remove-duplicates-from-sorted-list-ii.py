# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        dict={}
        curr=head
        dummy=ListNode(1024)
        temp=dummy
        while curr:
            if curr.val in dict:
                dict[curr.val]+=1
            else:
                dict[curr.val]=1
            curr=curr.next
        curr=head
        while curr:
            if dict[curr.val]==1:
                temp.next=ListNode(curr.val)
                temp=temp.next
            curr=curr.next
        return dummy.next
        








        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        