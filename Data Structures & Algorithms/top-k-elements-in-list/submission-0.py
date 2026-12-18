class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = []
        for num in nums:
            count[num] = count.get(num, 0) + 1
        for key, value in count.items():
            freq.append((key, value))
        freq.sort(key=lambda item: item[1], reverse=True)
        return [item[0] for item in freq[:k]]