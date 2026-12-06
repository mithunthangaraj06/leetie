# ──────────────────────────────────────────────────
# Problem  : 74. Search a 2D Matrix
# Difficulty: Medium
# Tags     : Array, Binary Search, Matrix
# Link     : https://leetcode.com/problems/search-a-2d-matrix/
# Runtime  : 0 ms (beats 0%)
# Memory   : 12184000 (beats 0%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):

  def searchMatrix(self, matrix, target):
    if not matrix or not matrix[0]:
      return False

    m, n = len(matrix), len(matrix[0])
    left, right = 0, m * n - 1

    while left <= right:
      mid = (left + right) // 2
      val = matrix[mid // n][mid % n]

      if val == target:
        return True
      elif val < target:
        left = mid + 1
      else:
        right = mid - 1

    return False