# ──────────────────────────────────────────────────
# Problem  : 2301. Match Substring After Replacement
# Difficulty: Hard
# Tags     : Array, Hash Table, String, String Matching
# Link     : https://leetcode.com/problems/match-substring-after-replacement/
# Runtime  : 2826 ms (beats 70%)
# Memory   : 12512000 (beats 70%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        allowed = collections.defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)
            
        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in allowed[sub[j]]:
                    match = False
                    break
            if match:
                return True
                
        return False
        