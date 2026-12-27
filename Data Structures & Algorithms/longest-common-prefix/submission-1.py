class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        prefix = ''

        for i in range (len(strs[0])):
            # iterate through as many times as lentgh of first word (maximum)
            for word in strs:
                # goes through words
                if i >= len(word) or word[i]!= strs[0][i]:
                    return prefix
        # check current index is still smaller than len of word 
        # check letter of current word is same as letter of next word 
        # either condition fails return current prefix

            prefix += strs[0][i]

        return prefix


        
   

        
        