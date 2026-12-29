class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        slist = s.strip().split(" ")
        strs = "NA"
        max = 0
        if len(slist)==1:
            return len(slist[0])

        for i in range(-1, - len(slist), -1):
            word = slist[-1]
            if " " in word or not word:
                continue
            else:
                max = len(word)
                strs= word
                break
        return max
        