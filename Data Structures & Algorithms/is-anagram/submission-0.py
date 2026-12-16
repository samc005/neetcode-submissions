class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictS = {}
        for letter in s:
            if letter in dictS:
                dictS[letter] += 1
            else:
                dictS[letter] = 1
        dictT = {}
        for letter in t:
            if letter in dictT:
                dictT[letter] += 1
            else:
                dictT[letter] = 1
        if dictT == dictS:
            return True
        else:
            return False
