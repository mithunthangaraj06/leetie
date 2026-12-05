# ──────────────────────────────────────────────────
# Problem  : 3884. First Matching Character From Both Ends
# Difficulty: Easy
# Tags     : Two Pointers, String
# Link     : https://leetcode.com/problems/first-matching-character-from-both-ends/
# Runtime  : 1 ms (beats 53%)
# Memory   : 12056000 (beats 81%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1