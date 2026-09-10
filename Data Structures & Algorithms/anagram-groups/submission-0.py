from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anag = defaultdict(list)

        for elem in strs:
            key = ''.join(sorted(elem))

            anag[key].append(elem)


        return list(anag.values())


        