"""
438. Find All Anagrams in a String

https://leetcode.com/problems/find-all-anagrams-in-a-string

NOTES
  * Use precomputation to find the bitmask of the substring starting at each
    index i. Compare the bitmask to the bitmask of `p`. Solves the problem in
    linear time.
"""
