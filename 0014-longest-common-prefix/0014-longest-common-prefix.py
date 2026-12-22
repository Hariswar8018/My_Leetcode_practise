
class Solution(object):
    def longestCommonPrefix(self, strs):
        full = strs[0]
        chars = ""

        for str1 in strs:
            if len(str1) <= len(full):
                full = str1

        for i in range(len(full)):
            matched = True

            for strd in strs:
                if full[i] != strd[i]:
                    matched = False
                    break

            if matched:
                chars += full[i]
            else:
                break

        return chars
