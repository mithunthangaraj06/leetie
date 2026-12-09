# ──────────────────────────────────────────────────
# Problem  : 92. Reverse Linked List II
# Difficulty: Medium
# Tags     : Linked List
# Link     : https://leetcode.com/problems/reverse-linked-list-ii/
# Runtime  : 0 ms (beats 100%)
# Memory   : 12048000 (beats 99%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def reverseBetween(self, head, left, right):
        if not head or left == right:
            return head
            
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        
        for _ in range(left - 1):
            prev = prev.next
            
        curr = prev.next
        for _ in range(right - left):
            temp = curr.next
            curr.next = temp.next
            temp.next = prev.next
            prev.next = temp
            
        return dummy.next