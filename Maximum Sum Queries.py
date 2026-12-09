from typing import List
import bisect

class Solution:
    def maximumSumQueries(self, nums1: List[int], nums2: List[int], queries: List[List[int]]) -> List[int]:

        n = len(nums1)
        m = len(queries)

        points = sorted(
            [(nums1[i], nums2[i], nums1[i] + nums2[i]) for i in range(n)],
            reverse=True
        )

        sorted_queries = sorted(
            [(x, y, i) for i, (x, y) in enumerate(queries)],
            reverse=True
        )

        ys = sorted(set(nums2))
        size = len(ys)

        seg = [-1] * (4 * size)

        def update(node, start, end, idx, val):
            if start == end:
                seg[node] = max(seg[node], val)
                return

            mid = (start + end) // 2

            if idx <= mid:
                update(node * 2, start, mid, idx, val)
            else:
                update(node * 2 + 1, mid + 1, end, idx, val)

            seg[node] = max(seg[node * 2], seg[node * 2 + 1])

        def query(node, start, end, l, r):
            if r < start or end < l:
                return -1

            if l <= start and end <= r:
                return seg[node]

            mid = (start + end) // 2

            return max(
                query(node * 2, start, mid, l, r),
                query(node * 2 + 1, mid + 1, end, l, r)
            )

        ans = [-1] * m
        p = 0

        for x, y, idx in sorted_queries:
            while p < n and points[p][0] >= x:
                a, b, s = points[p]
                pos = bisect.bisect_left(ys, b)
                update(1, 0, size - 1, pos, s)
                p += 1

            pos = bisect.bisect_left(ys, y)

            if pos < size:
                ans[idx] = query(1, 0, size - 1, pos, size - 1)

        return ans
