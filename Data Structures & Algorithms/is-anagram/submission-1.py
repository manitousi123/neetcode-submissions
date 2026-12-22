class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        # create a list of chars in s

        schars = []
        for char in s:
            schars.append(char)
        
        d = {ch: [0, 0] for ch in schars}

        for char in schars:
            d[char][0] += 1

        for char in t:
            if char in d:
                d[char][1] += 1
            else:
                return False

        for keys, values in d.items():
            if values[0] != values[1]:
                return False
        return True
        
        
        
        