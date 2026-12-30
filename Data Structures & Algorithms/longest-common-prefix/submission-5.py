class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        min_length = float('inf')

        for stri in strs:

            if len(stri) < min_length:

                min_length = len(stri)


        for i in range(min_length):

            for strin in strs:

                if strin[i] != strs[0][i]:

                    return strin[:i]


        return strs[0][:min_length]