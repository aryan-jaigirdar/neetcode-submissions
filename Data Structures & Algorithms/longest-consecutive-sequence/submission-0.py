class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        elements = set(nums)
        res = 0 


        for elem in elements:
            if elem - 1 not in elements:

                length = 0

                while elem + length in elements:
                    length += 1
                res = max(res, length)    
            
        return res