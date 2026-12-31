from typing import List

class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        n = len(nums)
        offset = 10001
        size = 20002

        bit = [0] * (size + 1)
        ans = [0] * n

        def update(i):
            while i <= size:
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0
            while i > 0:
                total += bit[i]
                i -= i & -i
            return total

        for i in range(n - 1, -1, -1):
            x = nums[i] + offset
            ans[i] = query(x - 1)
            update(x)

        return ans
