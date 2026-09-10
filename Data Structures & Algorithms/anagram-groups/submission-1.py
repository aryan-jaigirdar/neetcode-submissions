from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anag = {}

        for elem in strs:
            key = ''.join(sorted(elem))

            if key in anag:
                anag[key].append(elem)


            else:
                anag[key] = [elem]

        return anag.values()

            




        