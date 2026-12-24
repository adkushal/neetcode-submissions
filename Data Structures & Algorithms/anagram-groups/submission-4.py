class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        retList = []

        for s in strs:
            # sorted returns a mutable array (list). This cannot be used as a key
            # in a map, since keys need to be immutable to be hashable
            key = "".join(sorted(s))
            hashmap[key].append(s)

        for value in hashmap.values():
            retList.append(value)

        return retList



        