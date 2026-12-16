from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        unique = {}

        for i in nums:
            if i not in unique:
                unique[i] = 1
            else:
                unique[i] += 1
            
        final = sorted(unique.items(), key=lambda i: i[1], reverse=True)

        return [i[0] for i in final[:k]]
            

        