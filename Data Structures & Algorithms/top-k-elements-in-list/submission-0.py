class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        hashmap = {}
        output = []

        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1
        
        dummy = []
        for key, value in hashmap.items():
            dummy.append(value)
        
        dummy.sort() # [1, 2, 3]

        second_dummy = []
        for i in range(k):
            i = i + 1
            second_dummy.append(dummy[len(dummy) - i])

        threshold = min(second_dummy)

        for key, value in hashmap.items():
            if value >= threshold:
                output.append(key)
        
        return output