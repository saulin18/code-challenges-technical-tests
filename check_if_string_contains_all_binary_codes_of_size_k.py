# 1461. Check If a String Contains All Binary Codes of Size K
# Given a binary string s and an integer k, return true if every binary code of
# length k
# is a substring of s. Otherwise, return false.
# Example 1:
# Input:s = "00110110"
# k = 2
# Output: true
# Explanation: The binary codes of length 2 are "00", "01", "10" and "11". They
# can be all
# found as substrings at indices 0, 1, 3 and 2 respectively.
# Example 2:
# Input:s = "0110"
# k = 1
# Output: true
# Explanation: The binary codes of length 1 are "0" and "1", it is clear
# that both exist
# as a substring.

# Example 3:

# Input:s = "0110"
# k = 2
# Output: false
# Explanation: The binary code "00" is of length 2 and does not exist in the array.


# Constraints:

#     1 <= s.length <= 5 * 105
#     s[i] is either '0' or '1'.
#     1 <= k <= 20


class Solution:
    M = 10**9 + 7
    P = 131

    def hasAllCodes(self, s: str, k: int) -> bool:
        n = len(s)
        total_of_hashes = pow(2, k, self.M)

        # n is too short for the given k
        if n - k + 1 < total_of_hashes:
            return False

        window_hash = self._hash(s[n - k :])
        p_k_1 = pow(self.P, k - 1, self.M)

        all_hashes: set[int] = set()
        all_hashes.add(window_hash)

        for i in range(n - k - 1, -1, -1):
            if len(all_hashes) == total_of_hashes:
                return True

            v_in = ord(s[i]) - ord("a") + 1
            v_out = ord(s[i + k]) - ord("a") + 1

            window_hash = (
                v_in + ((window_hash - (v_out * p_k_1)) * self.P)
            ) % self.M

            all_hashes.add(window_hash)

        return len(all_hashes) == total_of_hashes

    def _hash(self, string: str) -> int:
        return (
            sum(
                (ord(char) - ord("a") + 1) * pow(self.P, index, self.M)
                for index, char in enumerate(string)
            )
            % self.M
        )
