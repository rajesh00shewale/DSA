class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        result = len(nums) != len(set(nums))
        return result  
        
                        