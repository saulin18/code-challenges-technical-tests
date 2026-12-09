# 686. Repeated String Match

# You are given two strings a and b​​​​​​​ consisting of lowercase English letters​​​​​​​.
# Return the minimum number of times you should repeat string a so that string b is a substring of it. If it is impossible
# for b​​​​​​ to be a substring of a after repeating it, return -1.
# Note: string "abc" repeated 0 times is "", repeated 1 time is "abc" and repeated 2 times is "abcabc".
# A subarray is a contiguous sequence of elements within an array. 
# Example 1:
# Input: a = "abcd", b = "cdabcdab"
# Output: 3
# Explanation: We return 3 because by repeating a three times "abcdabcdabcd", b is a substring of it.
# Example 2:
# Input: a = "a", b = "aa"
# Output: 2
# Constraints:

#     1 <= a.length, b.length <= 104
#     a and b consist of lowercase English letters.

class Solution:
    P: int = 131
    M: int = (10 ** 9) + 7
    def repeatedStringMatch(self, a: str, b: str) -> int:
        n = len(a)
        m = len(b)
        p_n_1 = pow(self.P, m - 1, self.M)

        # our target is b
        goal_hash= self._hash(b)
       
        q = ((m - 1) // n) + 1


        L = (q + 1) * n
        first_window = "".join([a[i % n]for i in range((L - m), L)])

        hash = self._hash(first_window)

        last_q = -1

        # if hash == goal_hash:
        #     last_q = q

        for i in range(L - m - 1, -1, -1):
    
            val_in = ord(a[i % n]) - ord("a") + 1
            val_out = ord(a[(i + m) % n]) - ord("a") + 1

            hash = (val_in + self.P * (hash - (val_out * p_n_1))) % self.M

            if hash == goal_hash:
                start = i
                end = start + m - 1
                last_q = (end // n) +1


        return last_q
    
    def _hash(self, string: str) -> int:
        return sum(
            (ord(char) - ord("a") + 1) * pow(self.P, index, self.M)
            for index, char in enumerate(string)
        ) % self.M
        

# class Solution():
#     def repeatedStringMatch(self, A, B):
#         def check(index):
#             return all(A[(i + index) % len(A)] == x
#                        for i, x in enumerate(B))

#         q = (len(B) - 1) // len(A) + 1

#         p, MOD = 113, 10**9 + 7
#         p_inv = pow(p, MOD-2, MOD)
#         power = 1

#         b_hash = 0
#         for x in map(ord, B):
#             b_hash += power * x
#             b_hash %= MOD
#             power = (power * p) % MOD

#         a_hash = 0
#         power = 1
#         for i in xrange(len(B)):
#             a_hash += power * ord(A[i % len(A)])
#             a_hash %= MOD
#             power = (power * p) % MOD

#         if a_hash == b_hash and check(0): return q

#         power = (power * p_inv) % MOD
#         for i in xrange(len(B), (q+1) * len(A)):
#             a_hash = (a_hash - ord(A[(i - len(B)) % len(A)])) * p_inv
#             a_hash += power * ord(A[i % len(A)])
#             a_hash %= MOD
#             if a_hash == b_hash and check(i - len(B) + 1):
#                 return q if i < q * len(A) else q+1

#         return -1

# class Solution:
#     def repeatedStringMatch(self, a: str, b: str) -> int:
#         #If a and b are exactly same, there is no repetition of string a
#         if a == b:
#             return 1

#         #Store the String a in temp
#         temp : str = a

#         #Count for the repetitions
#         count : int = 1

#         #Continue until the length of temmp surpasses that of b
#         while len(temp) < len(b):
#             temp += a
#             count += 1

#         #Return the count if the temp matches the goal
#         if b in temp:
#             return count

#         temp += a
#         count += 1

#         if b in temp:
#             return count

#         return -1
        