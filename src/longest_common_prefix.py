"""
14. Longest Common Prefix

https://leetcode.com/problems/longest-common-prefix
"""

import sys


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix: list[str] = []
        min_len = sys.maxsize
        for s in strs:
            if len(s) < min_len:
                min_len = len(s)

        i = min_len
        while i < min_len - 1:
            prefix[i] = strs[0][i]
            for s in strs:
                if s[i] != prefix[i]:
                    prefix.pop()
                    return "".join(prefix) if len(prefix) > 0 else ""
            i += 1

        return "".join(prefix)
