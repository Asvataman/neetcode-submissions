class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_k = math.ceil(max(piles)/(math.ceil(len(piles)/h)))
        l = 1
        r = res = max_k
 
        while l <= r:
            m = l + (r-l)//2
            time = 0
            for p in piles:
                time += math.ceil(float(p)/m)
            if time <= h:
                res = m
                r = m - 1
            else:
                l = m + 1
        return res