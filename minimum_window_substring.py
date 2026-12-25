# 76. Minimum Window Substring

# Given two strings s and t of lengths m and n respectively, return the minimum
# window substring of s such that every character in t (including duplicates)
# is included in the window. If there is no such substring, return the empty
# string "".
# The testcases will be generated such that the answer is unique.
# Example 1:
# Input:s = "ADOBECODEBANC"
# t = "ABC"
# Output: "BANC"
# Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C'
# from string t.
# Example 2:
# Input:s = "a"
# t = "a"
# Output: "a"
# Explanation: The entire string s is the minimum window.
# Example 3:
# Input:s = "a"
# t = "aa"
# Output: ""
# Explanation: Both 'a's from t must be included in the window.
# Since the largest window of s only has one 'a', return empty string.

# Constraints:
#     m == s.length
#     n == t.length
#     1 <= m, n <= 105
#     s and t consist of uppercase and lowercase English letters.

 

# Follow up: Could you find an algorithm that runs in O(m + n) time?

from collections import defaultdict


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        n = len(s)
        pattern_length = len(t)

        if n < pattern_length:
            # base case
            return ""

        if n == pattern_length and n == 1 and s == t:
            return s
        # every character in t including duplicates
        counter_of_t: defaultdict[str, int] = defaultdict(int)

        for char in t:
            counter_of_t[char] +=1

        chars_to_fullfill_in_window: int = len(counter_of_t)


        left = 0
        right = 0

        best_indexes: tuple[int, int] = (-1, -1)
        best_substring_length = 0
        while right < n:

            current_char = s[right]

            if current_char in counter_of_t:
                counter_of_t[current_char] -=1

            if current_char in counter_of_t and counter_of_t[current_char] == 0:
                chars_to_fullfill_in_window -=1

            # we found a valid window, and the question is asking for the minimum
            while chars_to_fullfill_in_window == 0:

                if best_substring_length == 0:
                    best_indexes = (left, right)
                    best_substring_length = (right - left ) + 1
                else:
                    actual_substr_length = (right - left) + 1

                    if actual_substr_length < best_substring_length:
                        best_indexes = (left, right)
                        best_substring_length = actual_substr_length

                
                char_going_out = s[left]
                if char_going_out in counter_of_t:
                    counter_of_t[char_going_out] +=1
                
                if char_going_out in counter_of_t and counter_of_t[char_going_out] > 0:
                    chars_to_fullfill_in_window +=1
                left +=1

            right +=1

        best_left, best_right = best_indexes

        if best_left == -1 and best_right == -1:
            return ""
        return s[best_left:best_right + 1]

        

s = "ADOBECODEBANC"       
t = "ABC"

Sol = Solution()
print(Sol.minWindow(s, t))
