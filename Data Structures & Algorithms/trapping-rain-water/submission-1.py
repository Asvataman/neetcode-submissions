class Solution:
    def trap(self, height: List[int]) -> int:
        res, i, j, l_peak, r_peak = 0, 0, len(height) - 1, 0, 0
        while i < j:
            l_peak = max(l_peak, height[i])
            r_peak = max(r_peak, height[j])
            if height[i] < height[j]:
                res += l_peak - height[i]
                i+=1
            else:
                res += r_peak - height[j]
                j -= 1
        return res