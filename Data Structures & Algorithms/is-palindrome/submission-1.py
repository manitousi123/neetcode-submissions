class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = s.strip().lower()

        salphanumeric = ''
        for char in s:
            if char.isalnum():
                salphanumeric += char

        if len(salphanumeric)  <= 1:
            return True
        
        
        startindex = 0
        endindex = len(salphanumeric) - 1

        pointer1 = salphanumeric[startindex]
        pointer2 = salphanumeric[endindex]

        while startindex != endindex:
            if endindex - startindex == 1:
                if pointer1 == pointer2:
                    return True
                return False
            if pointer1 != pointer2:
                return False
            startindex += 1
            endindex -= 1

            pointer1 = salphanumeric[startindex]
            pointer2 = salphanumeric[endindex]

        if pointer1 != pointer2:
            return False
        return True
            

        