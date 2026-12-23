from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hash_map = defaultdict(list)
        for i in strs:
            l = [0]*26

            for j in i:
                l[ord(j)-ord('a')] += 1

            hash_map[tuple(l)].append(i)
            
        result = []
        for i in hash_map:
            result.append(hash_map[i])

        return result

        