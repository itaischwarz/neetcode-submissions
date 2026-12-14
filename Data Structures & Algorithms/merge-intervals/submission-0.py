class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sorted_intervals = intervals.sort(key=lambda interval: interval[0])
        n = 0
        i = []
        active_interval = None
        while n < len(intervals):
            if not active_interval:
                active_interval = [intervals[n][0], intervals[n][1]]
                n+=1
                continue
            if not intervals[n][0] > active_interval[1]:
                if intervals[n][1] > active_interval[1]:
                    active_interval[1] = intervals[n][1]
                n+=1
                continue
            i.append(active_interval)
            active_interval = [intervals[n][0], intervals[n][1]]
        i.append(active_interval)
        return i
            
                
        