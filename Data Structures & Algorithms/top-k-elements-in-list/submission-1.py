class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        hashmap = {}
        output = []

        # create a hashmap mapping number in nums to frequency they come up
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1
        
        # create a dummy list to keep track of these frequencies
        dummy = []
        for key, value in hashmap.items():
            dummy.append(value)
        
        # sort the dummy list in order from least to greatest
        dummy.sort()

        # create a second dummy list to keep track of how many time k most frequent nums occured
        second_dummy = []
        for i in range(k):
            i = i + 1
            second_dummy.append(dummy[len(dummy) - i])
        
        # find the minimum of that list to use as a threshold for frequencies
        threshold = min(second_dummy)

        # go through our original map of elements to their frequency
        for key, value in hashmap.items():
            # each element with a frequency higher than the threshold gets appended
            if value >= threshold:
                output.append(key)
        
        return output