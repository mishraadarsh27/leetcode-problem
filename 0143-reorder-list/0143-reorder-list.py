# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        q = deque()

        curr = head 

        while curr:
            q.append(curr)
            curr = curr.next
        
        # popleft anni pop

        tail = ListNode(0)

        while q:
            first = q.popleft()
            tail.next = first
            tail = first

            if q:
                last = q.pop()
                tail.next = last
                tail = last
        
        tail.next = None