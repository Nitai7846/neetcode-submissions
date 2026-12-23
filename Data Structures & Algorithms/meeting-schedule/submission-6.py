"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        
        if not intervals:
            return True

        n = len(intervals)
        intervals.sort(key = lambda x:x.start)
        start = intervals[0].start
        end = intervals[0].end

        for i in range(1, n):
            new_start = intervals[i].start
            new_end = intervals[i].end

            if new_start<end:
                return False 
            else:
                start = new_start
                end = new_end 
        
        return True



