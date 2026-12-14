"""
Title: 1844. Replace All Digits with Characters
Difficulty: Easy
Topics: String
Link: https://leetcode.com/problems/replace-all-digits-with-characters/
Status: Solved
"""


class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        chars = list(s)
        for i in range(1, len(chars), 2):
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
        return ''.join(chars)
