"""
767. Reorganize String

https://leetcode.com/problems/reorganize-string

NOTES
  * Very easy, just use a stack.

At first I thought that this problem should be solved using a frequency map,
where the occurrences of each character is computed. I then started visualizing
"popping" characters off the frequency map to construct the string so that any
two adjacent characters are not the same. This immediately made me think of
using a stack and the solution became clear.

  First we initialize a new string, `res`, to be the first character in s.

  first append s[0]. Next,
  For a given string s,
  Given the string s of length n, if s[i] != s[i-1] add s[i] to the new string.
  If s[i] == s[i - 1], adding s[i] to the new string would cause two adjacent
  characters to be the same, therefore push it onto a stack.

Ah, this solution was too naive. It basically makes no assumptions about what
characters to use in order to exhaust the most frequent characters
"""


class Solution:
    def reorganizeString(self, s: str) -> str:
        res = s[0]
        stack: list[str] = []

        i = 1
        while i < len(s):
            if len(stack) > 0 and stack[-1] != res[-1]:
                res += stack.pop()
            elif s[i] != res[-1]:
                res += s[i]
                i += 1
            else:
                stack.append(s[i])
                i += 1

        while len(stack) > 0 and stack[-1] != res[-1]:
            res += stack.pop()

        return res if len(stack) == 0 else ""
