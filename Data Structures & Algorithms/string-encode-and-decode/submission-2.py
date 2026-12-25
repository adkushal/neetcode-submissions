class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ""

        size = []
        strings = []
        for s in strs:
            size.append(str(len(s)))
            size.append(",")
            strings.append(s)
        size[-1] = "#"
        retVal = "".join(size + strings)
        return retVal

    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []

        delimiter = s.find("#")
        sizestr = s[ : delimiter]
        strings = s[delimiter+1: ]

        size = [int(s) for s in sizestr.split(",")]
        retval = []
        start = end = 0

        for s in size:
            end = start + s
            retval.append(strings[start: end])
            start = end

        return retval

