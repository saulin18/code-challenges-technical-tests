# https://leetcode.com/problems/distinct-echo-substrings

# 1316. Distinct Echo Substrings
# Return the number of distinct non-empty substrings of text that can be written as the
# concatenation of some string with itself (i.e. it can be written as a + a where a
# is some string).

# Example 1:
# Input: text = "abcabcabc"
# Output: 3
# Explanation: The 3 substrings are "abcabc", "bcabca" and "cabcab".
# Example 2:
# Input: text = "leetcodeleetcode"
# Output: 2
# Explanation: The 2 substrings are "ee" and "leetcodeleetcode".
# Constraints:
#     1 <= text.length <= 2000
#     text has only lowercase English letters.


class Solution:
    P = 131
    M = 10**9 + 7

    def distinctEchoSubstrings(self, text: str) -> int:

        n = len(text)
        prefix_hashes: list[int] = [0]
        prefix_powers: list[int] = [1]

        for i in range(n):
            prefix_hashes.append(
                (prefix_hashes[-1] * self.P + (ord(text[i]) - ord("a") + 1)) % self.M
            )
            prefix_powers.append((prefix_powers[-1] * self.P) % self.M)

        seen: set[tuple[int, int]] = set()

        for i in range(n):
            for l in range(1, ((n - i) // 2 ) + 1):
                hash_of_first_half = (
                    prefix_hashes[l + i] - prefix_hashes[i] * prefix_powers[l] 
                ) % self.M

                if (hash_of_first_half, l) in seen:
                    continue

                hash_of_second_half = (
                    prefix_hashes[i + 2 * l]
                    - prefix_hashes[i + l] * prefix_powers[l]
                ) % self.M

                if hash_of_first_half == hash_of_second_half:
                    seen.add((hash_of_first_half, l))


        return len(seen)
                

