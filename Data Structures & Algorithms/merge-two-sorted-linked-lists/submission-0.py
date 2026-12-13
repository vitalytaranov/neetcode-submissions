# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
      head1 = list1
      head2 = list2
      result = ListNode()
      result_head = result

      while head1 or head2:
        if head1 != None and head2 != None and head1.val < head2.val:
          result_head.next = ListNode(head1.val)
          result_head = result_head.next
          head1 = head1.next
        elif head1 != None and head2 != None and head2.val < head1.val:
          result_head.next = ListNode(head2.val)
          result_head = result_head.next
          head2 = head2.next
        else:
          if head1:
            result_head.next = ListNode(head1.val)
            result_head = result_head.next
            head1 = head1.next
          if head2:
            result_head.next = ListNode(head2.val)
            result_head = result_head.next
            head2 = head2.next

      return result.next