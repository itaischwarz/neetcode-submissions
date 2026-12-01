from collections import defaultdict
from itertools import zip_longest
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1 = defaultdict(int)
        d2 = defaultdict(int)
        for v1, v2 in zip_longest(s, t, fillvalue=""):
            d1[v1] += 1
            d2[v2] += 1
        return d1 == d2