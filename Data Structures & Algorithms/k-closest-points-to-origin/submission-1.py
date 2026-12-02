class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        distances=[0]*len(points)
        result=[]
        for i in range(len(points)):
            x1,y1=points[i]
            distances[i] = (math.sqrt(x1**2 + y1**2),points[i] )        
        heapq.heapify(distances)
        for _ in range(k):
            result.append(heapq.heappop(distances)[1])
        return result


        # heapq.heapify(distances)
        # for _ in range(k):
        #     results.append(distances)