from typing import List


def findCheapestPrice(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
    # Initialize dp array with infinity (unreachable)
    dp = [float('inf')] * n
    dp[src] = 0  # Cost to reach source is 0
    
    # Iterate k+1 times (allowing up to k stops)
    for i in range(k + 1):
        # Create a temporary copy to avoid contamination within same iteration
        temp = dp.copy()
        
        # Process each flight
        for flight in flights:
            from_city = flight[0]
            to_city = flight[1]
            price = flight[2]
            
            # If source city is reachable, try to update destination
            if dp[from_city] != float('inf'):
                temp[to_city] = min(
                    temp[to_city],
                    dp[from_city] + price
                )
        
        # Update dp array for next iteration
        dp = temp
    
    # Return result: -1 if unreachable, otherwise the minimum cost
    return -1 if dp[dst] == float('inf') else dp[dst]


class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        return findCheapestPrice(n, flights, src, dst, k)
