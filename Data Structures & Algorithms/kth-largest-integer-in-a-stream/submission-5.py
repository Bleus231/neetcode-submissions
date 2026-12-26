import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        #creating alias for min_heap
        self.min_heap = nums

        #using heapify to create min_heap
        heapq.heapify(self.min_heap)

        #storing k_largest value in object
        self.k_largest = k


    def add(self, val: int) -> int:
        #pushing val onto min_heap
        heapq.heappush(self.min_heap,val)

        #trimming min_heap to have at most k elements to make it more efficient
        while len(self.min_heap) > self.k_largest:
            heapq.heappop(self.min_heap)

        #getting k largest elements
        k_largest_list = heapq.nlargest(self.k_largest,self.min_heap)   

        
        return k_largest_list[-1]