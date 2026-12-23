class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        result = []

        for i in range(len(nums)):
            dummy = target - nums[i]
            if dummy in nums:
                j = nums.index(dummy)
                result = [i, j]

        if result[0] > result[1]:
            result[0], result[1] = result[1], result[0] 
        return result


        


