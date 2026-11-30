class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for s in strs:
            char_count = [0]*26
            for i in range(len(s)):
                char_count[(ord(s[i])-ord('a'))%26] += 1
            if tuple(char_count) in res:
                res[tuple(char_count)].append(s)
            else:
                res[tuple(char_count)] = [s]
        return list(res.values())