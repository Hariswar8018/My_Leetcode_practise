class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        roman = {'I': 1,    'V': 5,    'X': 10,    'L': 50,    'C': 100,  'D': 500,'M': 1000
        }
        finalint = 0
        for i in range(len(s)):
            amt = roman.get(s[i])
            if i < len(s) - 1:
                nextamt = roman.get(s[i+1])
                if amt >= nextamt :
                    finalint = finalint + amt
                else:
                    finalint = finalint - amt
            else:
                finalint = finalint + amt

        return finalint
        
        