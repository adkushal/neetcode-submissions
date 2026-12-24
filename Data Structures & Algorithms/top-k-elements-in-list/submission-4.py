class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        retVal = []

        # Create a freq map
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        
        # We use bucket sort, to generate an array where
        # index is freq and value is list of items with that frequency

        buckets = [[] for _ in range(len(nums) + 1)]

        for key, value in freq.items():
            buckets[value].append(key)

        for i in range(len(buckets)-1, 0, -1):
            for j in buckets[i]:
                retVal.append(j)
                if len(retVal) == k:
                    return retVal

        