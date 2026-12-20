class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        #if the start and end are tied, doesn't count
        #can we just count the number of violations
        #[[1, 2], [2, 4], [1, 4]]
        #sort obviously
        #[[1, 2], [1, 4], [2, 4]] -> can we just do a greedy?
        
        intervals.sort() #sorts by start time (then end time as tiebreaker)
        removals = 0
        prev_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prev_end:
                #no overlap (note: touching at endpoints is allowed)
                prev_end = end
            else:
                #overlap: increment removals and keep the interval that ends earlier
                removals += 1
                prev_end = min(prev_end, end)
        return removals