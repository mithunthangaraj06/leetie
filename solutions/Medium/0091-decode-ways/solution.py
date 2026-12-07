# ──────────────────────────────────────────────────
# Problem  : 91. Decode Ways
# Difficulty: Medium
# Tags     : String, Dynamic Programming
# Link     : https://leetcode.com/problems/decode-ways/
# Runtime  : 1 ms (beats 85%)
# Memory   : 12184000 (beats 62%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def numDecodings(self, s):
        if not s or s[0] == '0':
            return 0
        
        prev2, prev1 = 1, 1
        
        for i in xrange(1, len(s)):
            curr = 0
            if s[i] != '0':
                curr += prev1
            two = int(s[i - 1:i + 1])
            if 10 <= two <= 26:
                curr += prev2
            prev2, prev1 = prev1, curr
            
        return prev1