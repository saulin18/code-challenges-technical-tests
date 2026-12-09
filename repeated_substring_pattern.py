# 459. Repeated Substring Pattern
# Given a string s, check if it can be constructed by taking a substring of it and appending
# multiple copies of the substring together
# Example 1:
# Input:s = "abab"
# Output: true
# Explanation: It is the substring "ab" twice.
# Example 2:
# Input:s = "aba"
# Output: false
# Example 3:
# Input:s = "abcabcabcabc"
# Output: true
# Explanation: It is the substring "abc" four times or the substring "abcabc" twice.
# Constraints:
#     1 <= s.length <= 104
#     s consists of lowercase English letters.


class Solution:
    P: int = 131
    M = 10**9 + 7

    def repeatedSubstringPattern(self, s: str) -> bool:

        n = len(s)
        virtual_length = n * 2
        p_n_1 = pow(self.P, n - 1, self.M)
 
        goal_hash = self._hash(s)

        first_window_string = "".join(
            [s[i % n] for i in range(virtual_length - n, virtual_length)]
        )

        hash = self._hash(first_window_string)

        # exclude first window (-1) and dont compare last window (virtual_length - n)
        for start in range(virtual_length - n - 1, 0, -1):
            v_in = ord(s[start % n]) - ord("a") + 1
            v_out = ord(s[start % n]) - ord("a") + 1

            hash = (v_in + self.P * (hash - v_out * p_n_1)) % self.M

            if hash == goal_hash:
                return True

        return False

    def _hash(self, string: str) -> int:
        return (
            sum(
                (ord(char) - ord("a") + 1) * pow(self.P, index, self.M)
                for index, char in enumerate(string)
            )
            % self.M
        )
