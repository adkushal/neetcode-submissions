class Solution:
    # We count the characters in each string instrad of sorting, 
    # Reducing the time complexity to O(N)
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)

        for s in strs:
            # A mutable array (list) cannot be used as a key in a map, 
            # since keys need to be immutable to be hashable. That's why we do Touple()
            char_count = [0] * 26
            for ch in s:
                char_count[ord(ch) - ord("a")] += 1
            hashmap[tuple(char_count)].append(s)

        return list(hashmap.values())



        