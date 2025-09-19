"""
767. Reorganize String

https://leetcode.com/problems/reorganize-string
"""

from unittest import TestCase

from src.reorganize_string import Solution


class TestSolution(TestCase):
    def test_1(self):
        exp = "aba"
        assert Solution().reorganizeString("aab") == exp


#     def test_2(self):
#         exp = ""
#         assert Solution().reorganizeString("aaab") == exp
#
#     # Do not increment if popping from stack
#     def test_3(self):
#         exp = "vlvov"
#         assert Solution().reorganizeString("vvvlo") == exp
#
#     # Do not blindly use first element in s
#     def test_4(self):
#         exp = "ababa"
#         assert Solution().reorganizeString("baaba") == exp
