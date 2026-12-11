class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) -1
        res = nums[0]
        while l <= r:
            m = l + (r-l)//2
            if nums[l] <= nums[r]:
                res = min(res, nums[l])
                break
            else:
                if nums[m] <= nums[r]:
                    r = m-1
                    res = min(res, nums[m])
                else:
                    l = m+1
        return res