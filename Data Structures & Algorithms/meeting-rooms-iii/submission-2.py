class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        countN = [0 for _ in range(n)]
        avail_heap = [i for i in range(n)]
        busy_heap = []
        heapq.heapify(avail_heap)
        meetings.sort(key = lambda x:x[0])
        for start, end in meetings:
            while busy_heap and busy_heap[0][0] <= start:
                _, idx = heapq.heappop(busy_heap)
                heapq.heappush(avail_heap, idx)
            if avail_heap:
                idx = heapq.heappop(avail_heap)
                heapq.heappush(busy_heap, (end, idx))
            else:
                avail_time, idx = heapq.heappop(busy_heap)
                heapq.heappush(busy_heap, (avail_time - start + end, idx))
            countN[idx] += 1
        ans = countN.index(max(countN))
        return ans