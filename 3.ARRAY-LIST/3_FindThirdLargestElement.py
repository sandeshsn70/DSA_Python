## Leetcode 414

from typing import List

class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        first = second = third = float("-inf")
        n = len(nums)

        for i in range(n):
            # Skip duplicates
            if nums[i] == first or nums[i] == second or nums[i] == third:
                continue

            if nums[i] > first:
                third = second
                second = first
                first = nums[i]
            elif nums[i] > second:
                third = second
                second = nums[i]
            elif nums[i] > third:
                third = nums[i]

        return third if third != float('-inf') else first


print(Solution().thirdMax([3,2,1]))       # 1 (third max)
print(Solution().thirdMax([1,2]))         # 2 (not enough distinct → return max)
print(Solution().thirdMax([2,2,3,1]))     # 1 (third distinct max)
print(Solution().thirdMax([5,2,2]))       # 5 (only 2 distinct → return max)
print(Solution().thirdMax([100,90,80,70]))# 80 (third max)
