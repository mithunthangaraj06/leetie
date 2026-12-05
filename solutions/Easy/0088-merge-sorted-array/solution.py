# ──────────────────────────────────────────────────
# Problem  : 88. Merge Sorted Array
# Difficulty: Easy
# Tags     : Array, Two Pointers, Sorting
# Link     : https://leetcode.com/problems/merge-sorted-array/
# Runtime  : 0 ms (beats 100%)
# Memory   : 12032000 (beats 83%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        i = m - 1
        j = n - 1
        k = m + n - 1
        
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1