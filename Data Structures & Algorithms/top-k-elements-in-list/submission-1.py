class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for i in range(len(nums)):
            counts[nums[i]] += 1
        counts = [[x,y] for x, y in counts.items()]
        sorted_counts = sorted(counts, key = lambda x:x[1])
        return [x[0] for x in sorted_counts[-k:]]


        