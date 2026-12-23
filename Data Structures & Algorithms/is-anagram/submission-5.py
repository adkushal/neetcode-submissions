class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        freq = defaultdict(int)
        for ch in s:
            freq[ch] += 1

        for ch in t:
            if ch not in freq:
                return False
            freq[ch] -= 1
            if freq[ch] == 0:
                del freq[ch]

        if len(freq) > 0:
            return False
        return True
        