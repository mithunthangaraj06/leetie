# ──────────────────────────────────────────────────
# Problem  : 3561. Resulting String After Adjacent Removals
# Difficulty: Medium
# Tags     : String, Stack, Simulation
# Link     : https://leetcode.com/problems/resulting-string-after-adjacent-removals/
# Runtime  : 720 ms (beats 100%)
# Memory   : 14288000 (beats 63%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        
        for ch in s:
            if stack:
                diff = abs(ord(ch) - ord(stack[-1]))
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(ch)
            
        return "".join(stack)