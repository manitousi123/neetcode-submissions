class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        indexMap = {}
        numMap = {}

        for i in range(len(numbers)):
            indexMap[i] = numbers[i]

            if numbers[i] in numMap:
                numMap[numbers[i]].append(i)
            else:
                numMap[numbers[i]] = [i]


        for index, value in indexMap.items():
            p = target - value
            if p in numMap:
                listOfIndexes = numMap[p]
                for j in listOfIndexes:
                    if j > index:
                        return [index + 1, j + 1]
        
