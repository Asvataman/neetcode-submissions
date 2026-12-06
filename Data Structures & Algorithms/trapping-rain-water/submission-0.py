class Solution:
    def trap(self, height: List[int]) -> int:
        res, peak, idx, i = 0, 0, 0, 0
        while i < len(height):
            if height[i] > peak:
                peak = height[i]
                idx = i
            i += 1 
        i , j = 0, len(height) - 1 
        peak = 0
        while i < idx:
            if height[i] > peak:
                peak = height[i] 
            else:
                res += (peak - height[i])
            i += 1
            print(i, res, peak)
        peak = 0
        while j > idx:
            if height[j] > peak:
                peak = height[j] 
            else:
                res +=  (peak - height[j])
            j -= 1
        return res