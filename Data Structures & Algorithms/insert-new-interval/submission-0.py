class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort(key=lambda x : x[0])
        output = [intervals[0]]

        for start, end in intervals:
            last = output[-1][1]

            if start <= last:
                output[-1][1] = max(output[-1][1], end)
            else:
                output.append([start, end])
            
        intervals = output
        return intervals