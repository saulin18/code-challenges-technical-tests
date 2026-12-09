# 796. Rotate String
# Given two strings s and goal, return true if and only if s can become goal after some number
# of shifts on s.
# A shift on s consists of moving the leftmost character of s to the rightmost position.
#     For example, if s = "abcde", then it will be "bcdea" after one shift.
# Example 1:
# Input: s = "abcde", goal = "cdeab"
# Output: true
# Explanation:
# Rotating s to the left by 2 positions moves "ab" to the end, resulting in "cdeab", which is equal
# to goal.
# Example 2:
# Input: s = "abcde", goal = "abced"
# Output: false
# Explanation:
# No sequence of rotations of s can produce "abced". The characters appear in a different
# relative order, so goal is not a rotation of s.
# Constraints:
#     1 <= s.length, goal.length <= 100
#     s and goal consist of lowercase English letters.

# class Solution:
#     def rotateString(self, s: str, goal: str) -> bool:
#         if len(s) != len(goal):
#             return False
#         return goal in s + s


class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False

        curr_substring = [char for char in s]

        prev_window_hash = self.hash(curr_substring)
        goal_window_hash = self.hash(goal)
        if prev_window_hash == goal_window_hash:
            return True

        n = len(s)

        power_k_minus_1 = pow(131, n - 1, 10**9 + 7)
        for i in range(n - 1,-1,-1):
            c = curr_substring[-1]
            curr_window_hash = self.compute_next_hash(
                prev_window_hash,
                c,
                c,
                power_k_minus_1,
            )
            if curr_window_hash == goal_window_hash:
                return True
            curr_substring.insert(0, curr_substring.pop())
            prev_window_hash = curr_window_hash
        return False

    def hash(self, string: str | list[str], power=131, modulo=10**9 + 7) -> int:
        return (
            sum((ord(char) - ord("a") + 1) * power**i for i, char in enumerate(string))
            % modulo
        )

    def compute_next_hash(
        self,
        prev_hash: int,
        char_going_out: str,
        char_coming_in: str,
        power_k_minus_1: int,
    ) -> int:
        val_in = ord(char_coming_in) - ord("a") + 1
        val_out = ord(char_going_out) - ord("a") + 1
        return (val_in + 131 * (prev_hash - val_out * power_k_minus_1)) % (10**9 + 7)
