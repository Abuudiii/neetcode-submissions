class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x : x[0])
        output = [intervals[0]]
        print(output)

        for start, end in intervals:
            last = output[-1][1]

            if start <= last:
                output[-1][1] = max(output[-1][1], end)
            else:
                output.append([start, end])

        return output