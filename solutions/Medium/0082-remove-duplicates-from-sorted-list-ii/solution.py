# ──────────────────────────────────────────────────
# Problem  : 82. Remove Duplicates from Sorted List II
# Difficulty: Medium
# Tags     : Linked List, Two Pointers
# Link     : https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/
# Runtime  : 1 ms (beats 82%)
# Memory   : 12328000 (beats 42%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def deleteDuplicates(self, head):
        dummy = ListNode(0, head)
        prev = dummy
        curr = head

        while curr:
            if curr.next and curr.val == curr.next.val:
                dup_val = curr.val
                while curr and curr.val == dup_val:
                    curr = curr.next
                prev.next = curr
            else:
                prev = curr
                curr = curr.next

        return dummy.next
        