class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        hashmap = {}

        for val in s:
            hashmap[val] = hashmap.get(val, 0) + 1
        
        for val in t:
            if val not in hashmap or hashmap[val] == 0:
                return False
            hashmap[val] -= 1

            if hashmap[val] == 0:
                del hashmap[val]
        
        if hashmap:
            return False
        return True

        