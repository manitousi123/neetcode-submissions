class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if len(nums) == 0:
            return 0
        elif len(nums) == 1:
            return 1

        hashmap = {}

        for num in nums:
            hashmap[num] = []

        # check first key
        for key, value in hashmap.items():
            if key - 1 in hashmap:
                continue
            dummy = key + 1
            while dummy in hashmap:
                value.append(dummy)
                dummy += 1
            
        longest_sequence = 0

        for key, value in hashmap.items():
            if len(value) > longest_sequence:
                longest_sequence = len(value)
        
        return longest_sequence + 1
    
