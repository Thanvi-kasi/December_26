import heapq
from typing import List

class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        courses.sort(key=lambda x: x[1])

        max_heap = []
        total_days = 0

        for duration, lastDay in courses:
            total_days += duration
            heapq.heappush(max_heap, -duration)

            if total_days > lastDay:
                longest = -heapq.heappop(max_heap)
                total_days -= longest

        return len(max_heap)
