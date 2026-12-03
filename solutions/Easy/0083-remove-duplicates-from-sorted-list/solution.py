# ──────────────────────────────────────────────────
# Problem  : 83. Remove Duplicates from Sorted List
# Difficulty: Easy
# Tags     : Linked List
# Link     : https://leetcode.com/problems/remove-duplicates-from-sorted-list/
# Runtime  : 4 ms (beats 17%)
# Memory   : 12152000 (beats 88%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def deleteDuplicates(self, head):
        curr = head

        while curr and curr.next:
            if curr.val == curr.next.val:
                curr.next = curr.next.next
            else:
                curr = curr.next

        return head