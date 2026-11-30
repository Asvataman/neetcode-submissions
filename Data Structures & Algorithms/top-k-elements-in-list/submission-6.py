class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for i in range(len(nums)):
            counts[nums[i]] += 1
        counts_list = [[-y,x] for x,y in counts.items()]
        max_h = []
        for i in range(len(counts_list)):
            heapq.heappush(max_h, tuple(counts_list[i]))
        res = []
        for i in range(k):
            k = heapq.heappop(max_h)
            res.append(k[1])
        return res

        
        freq = [[] for i in range(len(nums)+1)]
        for num, count in counts.items():
            freq[count].append(num)
        res = []
        for i in range(len(freq)-1, 0, -1):
            res = res + freq[i]
            if len(res) >= k:
                return res



        