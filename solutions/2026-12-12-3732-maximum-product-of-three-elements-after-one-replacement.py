"""
Title: 3732. Maximum Product of Three Elements After One Replacement
Difficulty: Medium
Topics: Array, Math, Greedy, Sorting
Link: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
Status: Solved

Approach: Greedy. Answer = (largest |x|) * (2nd largest |x|) * 10^5.
The replaced element takes +/-10^5, sign chosen to make the product positive.
Time: O(n) single pass | Space: O(1)
"""


class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        first = second = 0          # two largest absolute values
        for x in nums:
            a = abs(x)
            if a > first:
                first, second = a, first
            elif a > second:
                second = a
        return first * second * 100000
