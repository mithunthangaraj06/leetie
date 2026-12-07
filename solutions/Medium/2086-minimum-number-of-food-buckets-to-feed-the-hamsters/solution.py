# ──────────────────────────────────────────────────
# Problem  : 2086. Minimum Number of Food Buckets to Feed the Hamsters
# Difficulty: Medium
# Tags     : String, Dynamic Programming, Greedy
# Link     : https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
# Runtime  : 50 ms (beats 86%)
# Memory   : 13508000 (beats 86%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def minimumBuckets(self, hamsters):
        hamsters = list(hamsters)
        n = len(hamsters)
        buckets = 0
        for i in xrange(n):
            if hamsters[i] == 'H':
                if i > 0 and hamsters[i - 1] == 'B':
                    continue
                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters[i + 1] = 'B'
                    buckets += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters[i - 1] = 'B'
                    buckets += 1
                else:
                    return -1
        return buckets