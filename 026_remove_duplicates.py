# LeetCode 26: Remove Duplicates from Sorted Array
# Topic: Arrays, Two Pointers
# Difficulty: Easy

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        slow = 0

        for fast in range(1, len(nums)):
            if nums[slow] != nums[fast]:
                slow += 1
                nums[slow] = nums[fast]

        return slow + 1


# Time Complexity: O(n)
# Space Complexity: O(1)
