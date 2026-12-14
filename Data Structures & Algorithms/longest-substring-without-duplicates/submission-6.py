class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        x1 = 0
        l = 0
        for x2 in range(len(s)):
            while s[x2] in char_set:
                char_set.remove(s[x1])
                x1 += 1
            char_set.add(s[x2])
            l = max(l, x2 - x1 + 1)
        return l