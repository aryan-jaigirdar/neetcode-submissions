class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagram = {}

        for elem in strs:
            key = ''.join(sorted(elem))

            if key in anagram:
                anagram[key].append(elem)
            else:
                anagram[key] = [elem]

        return list(anagram.values())


        
        