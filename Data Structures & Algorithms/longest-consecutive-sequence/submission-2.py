from collections import defaultdict
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        edges = defaultdict(int)
        edges = {num: num for num in nums}
        d = defaultdict(int)
        for n in nums:
            if d[n]:
                continue
            d[n] = 1
            e = []
            if n == 1:
                print(d[2])
                print(d[0])
            if d[n-1]:
                d[n] += d[n-1]
                e.append(edges[n-1])            
            if d[n+1]:
                d[n] += d[n+1]
                e.append(edges[n+1])     
            if len(e) == 2:
                edges[e[0]] = e[1]
                edges[e[1]] = e[0]
                d[e[0]], d[e[1]] = d[n], d[n]
            elif len(e) == 1:
                edges[e[0]] = n
                edges[n] = e[0]
                d[e[0]] = d[n]
            # print(max(d.values()))
        return max(d.values())



            

        