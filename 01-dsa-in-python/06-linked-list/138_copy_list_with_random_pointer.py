"""
# Definition for a Node.
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution(object):
    def copyRandomList(self, head):
        old_to_copy = {None: None}
        curr=head
        while curr:
            copy=Node(curr.val)
            old_to_copy[curr]=copy
            curr=curr.next
        curr=head
        while curr:
            copy=old_to_copy[curr]
            copy.next=old_to_copy[curr.next]
            copy.random=old_to_copy[curr.random]
            curr=curr.next
        return old_to_copy[head]