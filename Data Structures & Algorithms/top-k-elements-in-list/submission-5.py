class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for num in nums:
            count[num] -= 1

        heap = []
        retVal = []

        for key, freq in count.items():
            heapq.heappush(heap, (freq, key))

        for i in range(k):
            freq, key = heapq.heappop(heap)
            retVal.append(key)

        return retVal
