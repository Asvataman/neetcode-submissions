class Solution:

    def encode(self, strs: List[str]) -> str:
        msg = ''
        for s in strs:
           msg += str(len(s)) + '/'
           msg += s
        return msg
            

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            char_len = ''
            while s[i] != '/':
                char_len += s[i]
                i += 1
            len_si = int(char_len)
            k = 0
            si = ''
            i += 1
            while k < len_si:
                si += s[i]
                i += 1
                k += 1
            res.append(si)
        return res

