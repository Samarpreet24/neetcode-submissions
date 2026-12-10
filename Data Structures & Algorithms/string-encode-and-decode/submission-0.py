class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res                          # fix 1: after the loop

    def decode(self, s: str) -> List[str]:
        res = []                            # fix 5: one name
        i = 0                               # fix 2: removed j = 1
        while i < len(s):                   # fix 3: no +1
            j = i
            while s[j] != "#":              # fix 4: s[j], not j
                j += 1
            length = int(s[i:j])
            res.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        return res                          # fix 6: after the loop