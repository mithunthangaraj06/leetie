# ──────────────────────────────────────────────────
# Problem  : 75. Sort Colors
# Difficulty: Medium
# Tags     : Array, Two Pointers, Sorting, Quicksort, Bubble Sort
# Link     : https://leetcode.com/problems/sort-colors/
# Runtime  : 1 ms (beats 25%)
# Memory   : 12120000 (beats 56%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def sortColors(self, nums):
        low, mid, high = 0, 0, len(nums) - 1
        
        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1