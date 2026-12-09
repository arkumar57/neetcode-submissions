# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        


        if head is None:

            return None
        
        # if head.next is None and n == 1:

        #     return None


        
        counter = 0

        temp = head

        while temp is not None:
            
            counter += 1

            temp = temp.next
        
        
        if counter == n:

            temp = head.next
            return temp
            
        
        temp = head
        prev = None

        while temp is not None:

            if counter == n:

                prev.next = prev.next.next

                break
            
            else:
                prev = temp

                temp = temp.next
            
            counter -= 1
        
        return head
        

        