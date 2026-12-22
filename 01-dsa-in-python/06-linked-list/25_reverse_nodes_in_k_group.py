class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        dummy=ListNode(0,head)
        fast=dummy
        while True:
            kth=self.getKth(fast,k)
            if not kth:
                break
            grpNext=kth.next
            prev=kth.next
            curr=fast.next
            while curr != grpNext:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            tmp = fast.next
            fast.next = kth
            fast = tmp
        return dummy.next
    def getKth(self, curr, k):
        while curr and k>0:
            curr=curr.next
            k-=1
        return curr

        
        
        