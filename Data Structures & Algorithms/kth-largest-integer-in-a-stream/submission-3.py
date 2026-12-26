import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.min_heap = nums
        heapq.heapify(self.min_heap)
        self.k_largest = k

        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)
        

    def add(self, val: int) -> int:
        heapq.heappush(self.min_heap,val)
        while len(self.min_heap) > self.k_largest:
            heapq.heappop(self.min_heap)
            
        k_largest_list = heapq.nlargest(self.k_largest,self.min_heap)

        return k_largest_list[-1]