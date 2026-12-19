class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        
        prev_counter = 0
        counter = 0
        for i in nums:
            if i == 1:
                counter += 1
                prev_counter = max(prev_counter,counter)
            else:
                    counter = 0
        
        return prev_counter