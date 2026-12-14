class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)
        while high > low:
            mid = (low+high)//2
            if self.fast_enough(piles, h, mid):
                print("Good:", mid)
                high = mid
            else:
                print("No good:", mid)
                low = mid + 1
        return low



    def fast_enough(self, piles, h, k):
        c = 0
        for pile in piles:
            c+= (pile + k - 1)//k
        return h>=c
        