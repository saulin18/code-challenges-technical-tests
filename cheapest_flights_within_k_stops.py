# 787. Cheapest Flights Within K Stops
# There are n cities connected by some number of flights. You are given an array flights where
# flights[i] = [fromi, toi, pricei] indicates that there is a flight from city fromi to city toi with cost pricei.
# You are also given three integers src, dst, and k, return the cheapest price from src to dst with at
#  most k stops. If there is no such route, return -1.
# Example 1:
# Input: n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1
# Output: 700
# Explanation:
# The graph is shown above.
# The optimal path with at most 1 stop from city 0 to 3 is marked in red and has cost 100 + 600 = 700.
# Note that the path through cities [0,1,2,3] is cheaper but is invalid because it uses 2 stops.
# Example 2:
# Input: n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 1
# Output: 200
# Explanation:
# The graph is shown above.
# The optimal path with at most 1 stop from city 0 to 2 is marked in red and has cost 100 + 100 = 200.
# Example 3:
# Input: n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 0
# Output: 500
# Explanation:
# The graph is shown above.
# The optimal path with no stops from city 0 to 2 is marked in red and has cost 500.
# Constraints:
#     2 <= n <= 100
#     0 <= flights.length <= (n * (n - 1) / 2)
#     flights[i].length == 3
#     0 <= fromi, toi < n
#     fromi != toi
#     1 <= pricei <= 104
#     There will not be any multiple flights between two cities.
#     0 <= src, dst, k < n
#     src != dst

from collections.abc import Sequence
import heapq
from collections import defaultdict


class Solution:
    def findCheapestPrice(
        self, n: int, flights: list[list[int]], src: int, dst: int, k: int
    ) -> int:

        adj_list: dict[int, list[tuple[int, int]]] = defaultdict(list)

        for city, to, price in flights:
            adj_list[city].append((to, price))

        state: dict[tuple[int, int], float] = defaultdict(lambda: float("inf"))
        state[(src, 0)] = 0

        pq: Sequence[tuple[float, int, int]] = []
        heapq.heappush(pq, (state[(src, 0)], 0, src))

        while pq:
            distance, stops, node = heapq.heappop(pq)

            if node == dst:
                return int(distance)

            if stops >= k + 1:
                continue
            
            if distance > state.get((node, stops), float("inf")):
                continue

            for neigh, cost in adj_list[node]:
                new_stop = stops + 1
                new_distance = distance + cost

                if state.get((neigh, new_stop), float("inf")) <= new_distance or new_stop >= k + 1:
                    continue

                state[(neigh, new_stop)] = new_distance

                heapq.heappush(pq, (new_distance, new_stop, neigh))

        return -1


# class Solution:
#     def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
#         # create adjaceny list {from : [(to,price)]}
#         # bfs - use minHeap (price, stops, to)
#         # iterate through cheapest price with stops < k
#             # if to == dst: return price
#             # if stops > k and to != dst: continue
#             # else add price, stops++, next_to  

#         # {0: [(1, 100)], 1: [(2, 100), (3, 600)], 2: [(0, 100), (3, 200)]}
#         prices = [float("inf")] * n
#         prices[src] = 0

#         adj = defaultdict(list)
#         for from_i, to, price in flights:
#             adj[from_i].append((to, price))
        
#         q = deque([(0,0,src)])
#         while q:
#             current_price, stops, to = q.popleft()
#             if stops > k:
#                 continue
            
#             for city, cost in adj[to]:
#                 newCost = current_price+cost
#                 if newCost < prices[city]:
#                     prices[city] = newCost
#                     q.append((newCost,stops+1,city))
        
#         return prices[dst] if prices[dst] != float("inf") else -1