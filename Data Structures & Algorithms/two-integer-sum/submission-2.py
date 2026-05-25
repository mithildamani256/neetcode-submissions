class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i, val in enumerate(nums):
            value = target - val

            if value in hashmap:
                return [hashmap[value], i]
            
            hashmap[val] = i

        return []