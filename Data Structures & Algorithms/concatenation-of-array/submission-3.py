class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        arr = [0] * n 

        for i in range(n):
            arr[i] = nums[i]
            
        return arr + nums
        



    


     
        