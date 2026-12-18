class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0

        asc = set(nums)
        count = 0
        longest = 0

        for num in nums:
            if num - 1 not in asc:
                count = 1
                while num + count in asc:
                    count += 1
                    
            longest = max(longest, count)

        return longest
        