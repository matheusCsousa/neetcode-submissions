class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hMap = {}
        ans = []
        for s in strs:
            pasw = [0]*255
            for l in s:
                pasw[ord(l)] += 1
            hMap[tuple(pasw)] = hMap.get(tuple(pasw), []) 
            hMap[tuple(pasw)].append(s) 
        for value in hMap.values():
            ans.append(value)
        return ans