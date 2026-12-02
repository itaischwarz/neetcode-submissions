class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        values = set(nums)
        best = 0
        for n in values:
            if n - 1 in values:
                continue

            end = n
            while end + 1 in values:
                end += 1

            best = max(best, end - n + 1)

        return best

            

        