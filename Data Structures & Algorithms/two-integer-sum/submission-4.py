class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        seen = {}

        for i in range(len(nums)):
            dummy = target - nums[i]
            if dummy in seen:
                return [seen[dummy], i]
            seen[nums[i]] = i


        


