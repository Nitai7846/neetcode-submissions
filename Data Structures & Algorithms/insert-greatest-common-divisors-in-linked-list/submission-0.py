# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        

        def insertNode(val, curr, nxt):
            newNode = ListNode(val, nxt)
            curr.next = newNode

        def get_gcd(val1, val2):

            max_gcd = 1
            for i in range(1,min(val1,val2)+1):
                if val1 % i == 0 and val2 % i == 0:
                    max_gcd = i 
            return max_gcd 
        
        temp = head 

        while temp and temp.next:

            
            val1 = temp.val
            val2 = temp.next.val 
            nxt = temp.next 

            gcd = get_gcd(val1, val2)
            insertNode(gcd,temp,temp.next)

            temp = nxt 
        
        return head 



            

