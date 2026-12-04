class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stack = [] #index, height
        for i, h in enumerate(heights):
            start = i
            while(stack and h < stack[-1][1]):
                start, height = stack.pop()
                res = max(res, height * (i - start))
            stack.append((start, h))
        n = len(heights)
        for start, height in stack:
            res = max(res, height * (n-start))
        return res