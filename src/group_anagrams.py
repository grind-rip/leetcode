"""
49. Group Anagrams

https://leetcode.com/problems/group-anagrams

NOTES
  * An anagram is a word or phrase formed by rearranging the letters of a
    different word or phrase, typically using all the original letters exactly
    once.

OK, *now* I feel like we can use a hash to identify anagrams. Given that an
anagram can be identified using a 26 element array, where each index holds the
count for a character in the anagram, a hash of the string generated from the
concatenation of the 26 element array can be used to uniquely identify an
anagram:

  Example:

    "abc"

    1 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
    a b c d e f g h i j k l m n o p q r s t u v w x y z

The time complexity of this solution is O(NK), where `N` is the length of
`strs` and `K` is the maximum length of a string in `strs`.
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d: dict[tuple, list[str]] = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                # `ord` is used to get the integer Unicode code point of a
                # given character. Ex: 'a' = 97
                count[ord("a") - ord(c)] += 1
            k = tuple(count)
            # NOTE: If you use a `defaultdict` for `d`, you can forgo the check
            # for `k` in `d`.
            #
            # The special feature of a defaultdict is that it automatically
            # assigns a default value to a key that does not exist in the
            # dictionary.
            if k in d:
                d[tuple(count)].append(s)
            else:
                d[k] = [s]
        return list(d.values())
