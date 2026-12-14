from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d = defaultdict(int)
        d[0] = 1
        t = 0
        s = 0
        for num in nums:
            l = k-num
            s+=d[t-l]
            t+=num
            d[t]+=1
        return s
            


            
            