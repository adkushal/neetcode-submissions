class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = set()
        global_max = 0
        for num in nums:
            count.add(num)

        # Iterate over the set, not the list to avoid processing duplicates
        for num in count:
            # Not start of sequence, skip
            if num-1 in count:
                continue
            local_max = 1
            while num+1 in count:
                local_max += 1
                num = num+1

            global_max = max(global_max, local_max)

        return global_max

            

        