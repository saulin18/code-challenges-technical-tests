# 28. Find the Index of the First Occurrence in a String
# Given two strings needle and haystack, return the index of the first occurrence
#  of needle in haystack, or -1 if needle is not part of haystack.
# Example 1:
# Input: haystack = "sadbutsad", needle = "sad"
# Output: 0
# Explanation: "sad" occurs at index 0 and 6.
# The first occurrence is at index 0, so we return 0.
# Example 2:
# Input: haystack = "leetcode", needle = "leeto"
# Output: -1
# Explanation: "leeto" did not occur in "leetcode", so we return -1.
# Constraints:

#     1 <= haystack.length, needle.length <= 104
#     haystack and needle consist of only lowercase English characters.


#  class Solution(object):

#     def strStr(self, haystack, needle):
#         if haystack == "" and needle == "":
#             return 0

#         if haystack.startswith(needle):
#             return 0

#         if len(haystack) < len(needle):
#             return -1

#         start = 0
#         while start + len(needle) <= len(haystack):
#             if haystack[start: start + len(needle)] == needle:
#                 return start
#             start += 1

#         return -1


# Efficient solution using rolling hashing
class Solution:
    P: int = 131
    M = 10**9 + 7

    def strStr(self, haystack: str, needle: str) -> int:

        n = len(haystack)
        m = len(needle)

        if n < m:
            return -1

        goal_hash = self.hash(needle)

        hash = self.hash(haystack[-m:])

        last_index = -1
        if goal_hash == hash:
             last_index = n - m

        p_n_1 = pow(self.P, m - 1, self.M)

        for index in range(n - 1 - m, -1, -1):
            v_in = ord(haystack[index]) - ord("a") + 1
            v_out = ord(haystack[index + m]) - ord("a") + 1
            hash = (v_in + self.P * (hash - v_out * p_n_1)) % self.M

            if goal_hash == hash:
                last_index = index

        return last_index

    def hash(self, string: str) -> int:
        return (
            sum(
                ((ord(char) - ord("a") + 1) * pow(self.P, index, self.M))
                for index, char in enumerate(string)
            )
            % self.M
        )
