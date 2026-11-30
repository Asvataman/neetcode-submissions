class Solution:

    def encode(self, strs: List[str]) -> str:
        msg = ''
        print(strs)
        for s in strs:
           msg += str(len(s)) + '/'
           msg += s
        print(msg)
        return msg
            

    def decode(self, s: str) -> List[str]:
        res = []
        print(s)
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

