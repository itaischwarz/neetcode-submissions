from collections import defaultdict
class Solution:
    def rob(self, nums: List[int]) -> int:
        r = defaultdict(int)
        def rob_house(i: int):
            if i >= len(nums):
                return 0
            if r[i]:
                return r[i]
            if i+1 == len(nums):
                return nums[i]
            r[i] = max(nums[i] + rob_house(i+2), nums[i+1] + rob_house(i+3))
            return r[i]

        return max(rob_house(0), rob_house(1))



        