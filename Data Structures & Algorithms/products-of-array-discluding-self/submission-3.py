class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        # create 2 previx arrays, 1 with everything before i
        # And 1 with everything after i
        # Input [a, b, c, d]
        # [1, a, ab, abc]
        # [bcd, cd, d, 1]

        left_prefix = [1] * len(nums)
        right_prefix = [1] * len(nums)

        for i in range(1, len(nums)):
            left_prefix[i] = left_prefix[i-1] * nums[i-1]

        for j in range(len(nums)-2, -1, -1):
            right_prefix[j] = right_prefix[j+1] * nums[j+1]


        retlist = [1] * len(nums)
        for i in range(0, len(nums)):
            retlist[i] = left_prefix[i] * right_prefix[i]

        return retlist
