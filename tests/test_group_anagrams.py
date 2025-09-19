"""
49. Group Anagrams

https://leetcode.com/problems/group-anagrams
"""

from unittest import TestCase

from src.group_anagrams import Solution


class TestSolution(TestCase):
    def test_1(self):
        exp = [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
        assert (
            Solution().groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]).sort()
            == exp.sort()
        )

    def test_2(self):
        exp = [[""]]
        assert Solution().groupAnagrams([""]).sort() == exp.sort()

    def test_3(self):
        exp = [["a"]]
        assert Solution().groupAnagrams(["a"]).sort() == exp.sort()
