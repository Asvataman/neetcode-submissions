class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p = 1
        p_z = 1
        res = []
        zero_count = 0
        for num in nums:
            if num == 0:
                zero_count += 1
        if zero_count == 1:
            for num in nums:
                if num != 0 : p_z *= num
        
        for num in nums:
            p *= num
        for num in nums:
            if num == 0 and zero_count == 1:
                res.append(p_z)
            elif num == 0:
                res.append(p)
            else:
                res.append(int(p/num))
        return res
