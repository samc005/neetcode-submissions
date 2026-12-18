class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0

        asc = sorted(nums)
        count = 1
        longest = 1

        for i in range(len(asc) - 1):
            if asc[i+1] == asc[i] + 1:
                count += 1

            elif asc[i+1] == asc[i]:
                continue

            else:
                count = 1

            longest = max(longest, count)

        return longest
        