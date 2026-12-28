class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        r = []
        for i in range(len(strs)):
            res = sorted(strs[i])
            res = "".join(res)
            seen[res] = seen.get(res, []) + [strs[i]]

        for val in seen:
            r.append(seen[val])

        return sorted(r, key = len)