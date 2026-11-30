class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            char_count = [0]*26
            for i in range(len(s)):
                char_count[(ord(s[i])-ord('a'))] += 1
            res[tuple(char_count)].append(s)
        return list(res.values())