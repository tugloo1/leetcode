from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash = {}
        for i in strs:
            l = list(i)
            l.sort()
            t = tuple(l)
            if t in hash:
                hash[t].append(i)
            else:
                hash[t] = [i]
        return [items for items in hash.values()]


if __name__ == '__main__':
    print(Solution().groupAnagrams(["eat","tea","tan","ate","nat","bat"]))
