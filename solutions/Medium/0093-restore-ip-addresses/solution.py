# ──────────────────────────────────────────────────
# Problem  : 93. Restore IP Addresses
# Difficulty: Medium
# Tags     : String, Backtracking
# Link     : https://leetcode.com/problems/restore-ip-addresses/
# Runtime  : 2 ms (beats 92%)
# Memory   : 12288000 (beats 38%)
# Language : python
# Copyright: (c) 2026 mithunthangaraj06. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def restoreIpAddresses(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        n = len(s)
        if n < 4 or n > 12:
            return []

        res = []

        def backtrack(start, parts):
            if len(parts) == 4:
                if start == n:
                    res.append(".".join(parts))
                return

            remaining_chars = n - start
            remaining_parts = 4 - len(parts)
            # Prune impossible branches early
            if remaining_chars < remaining_parts or remaining_chars > remaining_parts * 3:
                return

            for length in range(1, 4):
                if start + length > n:
                    break
                segment = s[start:start + length]
                # Reject leading zeros like "00" or "01"
                if len(segment) > 1 and segment[0] == "0":
                    break
                if int(segment) > 255:
                    break

                parts.append(segment)
                backtrack(start + length, parts)
                parts.pop()

        backtrack(0, [])
        return res