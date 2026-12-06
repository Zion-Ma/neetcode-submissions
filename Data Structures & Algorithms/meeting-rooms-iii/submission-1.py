class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        countN = [0 for _ in range(n)]
        avail_heap = [(i, 0) for i in range(n)]
        busy_heap = []
        heapq.heapify(avail_heap)
        meetings.sort(key = lambda x:x[0])
        for i in range(len(meetings)):
            while busy_heap and busy_heap[0][0] <= meetings[i][0]:
                available_time, idx = heapq.heappop(busy_heap)
                heapq.heappush(avail_heap, (idx, available_time))
            if avail_heap:
                idx, available_time = heapq.heappop(avail_heap)
                delay_time = 0
            else:
                available_time, idx = heapq.heappop(busy_heap)
                delay_time = available_time - meetings[i][0]
            heapq.heappush(busy_heap, (meetings[i][1] + delay_time, idx))
            countN[idx] += 1
        ans_idx, count = 0, 0
        print(countN)
        for j in range(len(countN)):
            if countN[j] > count:
                ans_idx = j
                count = countN[j]
        return ans_idx