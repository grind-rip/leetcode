"""
33. Search in Rotated Sorted Array

https://leetcode.com/problems/search-in-rotated-sorted-array

NOTES:
  * Iterate through the array once to find the pivot point, then use binary
    search (O(log n)).

Given the following constraints:

  1. You must write an algorithm with O(log n) time complexity.
  2. `nums` is an ascending array that is possibly rotated.


We can then,

  1. Use the pivot point as an offset in binary search.
  2. Create a new, sorted array from the two sorted arrays (requires O(n) space
     complexity).
"""
