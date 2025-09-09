class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals = sorted(intervals, key=lambda x: x[0])
        write = 0
        for i in range(1, len(intervals)):
            if intervals[write][1] >= intervals[i][0]:
                intervals[write][1] = intervals[write][1] if intervals[write][1] >= intervals[i][1] else intervals[i][1]
            else:
                write += 1
                intervals[write] = intervals[i]

        return intervals[:write+1]
        
