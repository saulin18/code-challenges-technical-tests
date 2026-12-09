# 1456. Maximum Number of Vowels in a Substring of Given Length

# Given a string s and an integer k, return the maximum number of vowel letters in any substring
# of s with length k.
# Vowel letters in English are 'a', 'e', 'i', 'o', and 'u'.
# Example 1:
# Input: s = "abciiidef", k = 3
# Output: 3
# Explanation: The substring "iii" contains 3 vowel letters.
# Example 2:
# Input: s = "aeiou", k = 2
# Output: 2
# Explanation: Any substring of length 2 contains 2 vowels.
# Example 3:
# Input: s = "leetcode", k = 3
# Output: 2
# Explanation: "lee", "eet" and "ode" contain 2 vowels.
# Constraints:
#     1 <= s.length <= 105
#     s consists of lowercase English letters.
#     1 <= k <= s.length

class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        max_number_of_vowels = float("-inf")

        left = 0
        right = 0
        
        vowels_in_window = 0
        while right < len(s):

            char_going_in = s[right]

            if char_going_in in "aeiou":
                vowels_in_window += 1

            while right - left + 1> k:
                char_going_out = s[left]

                if char_going_out in "aeiou":
                    vowels_in_window -= 1

                left += 1

            right += 1

            max_number_of_vowels = max(max_number_of_vowels, vowels_in_window)

        return int(max_number_of_vowels) if max_number_of_vowels != float("-inf") else 0


# class Solution:
#     def maxVowels(self, s: str, k: int) -> int:
#         vowels = {'a','e','i','o','u'}
#         max_vowels = 0
#         for st in s[:k]:
#             if st in vowels:
#                 max_vowels+=1
#         curr_vow_count = max_vowels
#         for right in range(k,len(s)):
#             incoming = s[right]
#             if incoming in vowels:
#                 curr_vow_count += 1
#             outgoing = s[right-k]
#             if outgoing in vowels:
#                 curr_vow_count -= 1

#             max_vowels = max(max_vowels, curr_vow_count)

#         return max_vowels