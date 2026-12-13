import heapq

class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        
        #when to use the ladder, how to know its time to use the laddes
        # 'backtest' the earlier decisions
        # encountering a larger distance to climb, switch in the ladder, add prev ladder distance to bricks used
        # keep track of ladders used in a min heap, ladders used for the shortest distance. 


        min_heap = []
        ladders_used = 0
        bricks_used = 0
        
        

        for i in range(len(heights)-1):
            cur, nxt = heights[i], heights[i+1]
            climb = nxt - cur
            if climb <= 0:
                continue
            if ladders_used < ladders: #use ladder by default, add to bricks_used counter when heappop called
                heapq.heappush(min_heap, climb)
                ladders_used += 1
            else: #no more available ladders
                if min_heap and min_heap[0] < climb: #new climb is bigger: give it the ladder
                    cost = heapq.heappop(min_heap) # smallest ladder climb moves to bricks
                    heapq.heappush(min_heap, climb)
                else: 
                    #this turns jump is smaller than top of heap
                    cost = climb
                if bricks_used + cost > bricks:
                    return i
                else:
                    bricks_used += cost


        return len(heights) - 1 #did not run out of bricks or ladders



