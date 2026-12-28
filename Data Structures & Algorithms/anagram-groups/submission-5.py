class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for i in range(len(strs)):
            res = sorted(strs[i])
            res = "".join(res)
            seen[res] = seen.get(res, []) + [strs[i]]



        return list(seen.values())