class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        iso_map = {}

        for i in range(len(s)):
            if s[i] in iso_map and iso_map[s[i]] != t[i]:
                return False
            iso_map[s[i]] = t[i]

        iso_map.clear()

        for i in range(len(t)):
            if t[i] in iso_map and iso_map[t[i]] != s[i]:
                return False
            iso_map[t[i]] = s[i]

        return True