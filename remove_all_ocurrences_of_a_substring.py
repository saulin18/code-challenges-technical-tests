# 1910. Remove All Occurrences of a Substring
# Given two strings s and part, perform the following operation
#  on s until all occurrences of the substring part are removed:

# Find the leftmost occurrence of the substring part and remove
# it from s.

# Return s after removing all occurrences of part.

# A substring is a contiguous sequence of characters in a
# string.
# Example 1:

# Input:s = "daabcbaabcbc"
# part = "abc"
# Output: "dab"
# Explanation: The following operations are done:
# - s = "daabcbaabcbc", remove "abc" starting at index 2, so s = "dabaabcbc".
# - s = "dabaabcbc", remove "abc" starting at index 4, so s = "dababc".
# - s = "dababc", remove "abc" starting at index 3, so s = "dab".
# Now s has no occurrences of "abc".

# Example 2:
# Input:s = "axxxxyyyyb"
# part = "xy"
# Output: "ab"
# Explanation: The following operations are done:
# - s = "axxxxyyyyb", remove "xy" starting at index 4 so s = "axxxyyyb".
# - s = "axxxyyyb", remove "xy" starting at index 3 so s = "axxyyb".
# - s = "axxyyb", remove "xy" starting at index 2 so s = "axyb".
# - s = "axyb", remove "xy" starting at index 1 so s = "ab".
# Now s has no occurrences of "xy".


# Constraints:

#     1 <= s.length <= 1000
#     1 <= part.length <= 1000
#     s​​​​​​ and part consists of lowercase English letters.


# class Solution:
#     P = 131
#     M = 10**9 + 7

#     def removeOccurrences(self, s: str, part: str) -> str:

#         n = len(s)
#         window_size = len(part)

#         if window_size > n:
#             return s

#         s = "".join([s[i] for i in range(n - 1, -1, -1)])

#         part = "".join([part[i] for i in range(window_size - 1, -1, -1)])

#         p_n__1 = pow(self.P, window_size - 1, self.M)

#         window_hash = self._hash(s[-window_size:])
#         goal_hash = self._hash(part)

#         i = n - window_size
#         while i > -1:
#             if window_hash == goal_hash:
#                 s = s[:i] + s[i + window_size :]
#                 n = len(s)
#                 window_hash = self._hash(s[-window_size:])
#                 i = n - window_size
#             else:
#                 if i == 0:
#                     break
#                 v_in = ord(s[i - 1]) - ord("a") + 1
#                 v_out = ord(s[i - 1 + window_size]) - ord("a") + 1

#                 window_hash = (
#                     v_in + (window_hash - (v_out * p_n__1)) * self.P
#                 ) % self.M

#                 i -= 1

#         return "".join([s[i] for i in range(n - 1, -1, -1)])

#     def _hash(self, string: str) -> int:
#         return (
#             sum(
#                 (ord(char) - ord("a") + 1) * pow(self.P, i, self.M)
#                 for i, char in enumerate(string)
#             )
#             % self.M
#         )


class Solution:
    P = 131
    M = 10**9 + 7

    def removeOccurrences(self, s: str, part: str) -> str:
        n: int = len(s)
        # window size
        m: int = len(part)
        if m > n:
            return s
        stack: list[str] = []

        last_char: str = part[-1]
        p_m = pow(self.P, m, self.M)
        goal_hash: int = self._hash(part)

        hashes_stack: list[int] = [0]
        for i in range(n):
            stack.append(s[i])
           
            hashes_stack.append(
                ((hashes_stack[-1] * self.P) + (ord(s[i]) - ord("a") + 1)) % self.M
            )
            stack_length = len(stack)

            if stack_length >= m and stack[-1] == last_char:
                hash_of_piece_of_stack = (
                    hashes_stack[stack_length] - hashes_stack[stack_length - m] * p_m
                ) % self.M

                if hash_of_piece_of_stack == goal_hash:
                    counter: int = m
                    while counter > 0:
                        stack.pop()
                        counter -= 1
                        hashes_stack.pop()

        return "".join(stack)

    def _hash(self, string: str) -> int:
        hash = 0

        for char in string:
            hash = ((hash  * self.P) + (ord(char) - ord("a") + 1)) % self.M

        return hash


# class Solution:
#     P = 131
#     M = 10**9 + 7

#     def removeOccurrences(self, s: str, part: str) -> str:

#         n = len(s)
#         window_size = len(part)

#         if window_size > n:
#             return s

#         s = "".join([s[i] for i in range(n - 1, -1, -1)])

#         part = "".join([part[i] for i in range(window_size - 1, -1, -1)])

#         p_n__1 = pow(self.P, window_size - 1, self.M)

#         window_hash = self._hash(s[-window_size:])
#         goal_hash = self._hash(part)

#         i = n - window_size
#         while i > -1:
#             if window_hash == goal_hash:
#                 s = s[:i] + s[i + window_size :]
#                 n = len(s)
#                 window_hash = self._hash(s[-window_size:])
#                 i = n - window_size
#             else:
#                 if i == 0:
#                     break
#                 v_in = ord(s[i - 1]) - ord("a") + 1
#                 v_out = ord(s[i - 1 + window_size]) - ord("a") + 1

#                 window_hash = (
#                     v_in + (window_hash - (v_out * p_n__1)) * self.P
#                 ) % self.M

#                 i -= 1

#         return "".join([s[i] for i in range(n - 1, -1, -1)])

#     def _hash(self, string: str) -> int:
#         return (
#             sum(
#                 (ord(char) - ord("a") + 1) * pow(self.P, i, self.M)
#                 for i, char in enumerate(string)
#             )
#             % self.M
#         )

# class Solution:
#     def removeOccurrences(self, s: str, part: str) -> str:
#         while part in s:
#             s=s.replace(part,"",1)
#         return s

# class Solution:
#     def removeOccurrences(self, s: str, part: str) -> str:
#         stack = []
#         m = len(part)
#         target = list(part)

#         for ch in s:
#             stack.append(ch)
#             # Check if the top of the stack matches 'part'
#             if len(stack) >= m and stack[-m:] == target:
#                 del stack[-m:]

#         return "".join(stack)
