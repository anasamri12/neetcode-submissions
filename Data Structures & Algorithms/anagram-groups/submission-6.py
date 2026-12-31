class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}

        for i in strs:
            sort = "".join(sorted(i))
            if sort in result:
                result[sort].append(i)
            else:
                result[sort] = [i]

        return list(result.values())