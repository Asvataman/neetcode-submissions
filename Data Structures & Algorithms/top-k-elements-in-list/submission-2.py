class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for i in range(len(nums)):
            counts[nums[i]] += 1
        freq = [[] for i in range(len(nums)+1)]
        for nums, count in counts.items():
            freq[count].append(nums)
        res = []
        for i in range(len(freq)-1, 0, -1):
            res = res + freq[i]
            if len(res) >= k:
                return res



        