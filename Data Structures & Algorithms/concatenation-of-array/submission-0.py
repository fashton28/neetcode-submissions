class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
    
        final_array = nums.copy()

        for i in nums:
            final_array.append(i)
        return final_array