class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        for val in nums:
            hashmap[val] = hashmap.get(val, 0) + 1
        
        heap = []

        for val in hashmap:
            heapq.heappush(heap, (-hashmap[val], val))

        result = []
        
        for _ in range(k):
            current = heapq.heappop(heap)
            result.append(current[1])

        return result