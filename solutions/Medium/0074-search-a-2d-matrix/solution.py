# ──────────────────────────────────────────────────
# Problem  : 74. Search a 2D Matrix
# Difficulty: Medium
# Tags     : Array, Binary Search, Matrix
# Link     : https://leetcode.com/problems/search-a-2d-matrix/
# Runtime  : 0 ms (beats 0%)
# Memory   : 12076000 (beats 0%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def searchMatrix(self, matrix, target):
        for row in matrix:
            left = 0
            right = len(row) - 1

            while left <= right:
                mid = (left + right) // 2

                if row[mid] == target:
                    return True
                elif row[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

        return False