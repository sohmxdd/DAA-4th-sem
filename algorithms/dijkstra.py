import heapq
from typing import Tuple, List, Dict

def dijkstra(graph: Dict[str, List[Tuple[str, int]]], start: str, end: str) -> Tuple[List[str], int]:
    """
    Find the shortest path between two cities using Dijkstra's algorithm.
    
    ALGORITHM EXPLANATION (for viva):
    - Uses GREEDY approach with min-heap priority queue
    - Always explores the nearest unvisited city first
    - Updates distances to neighbors (relaxation step)
    - Backtracks using parent pointers to reconstruct path
    
    Time Complexity: O((V + E) log V) where V = vertices, E = edges
    Space Complexity: O(V) for distances, previous nodes, and priority queue
    
    Args:
        graph (Dict): Adjacency list {city: [(neighbor, distance), ...]}
        start (str): Starting city name
        end (str): Destination city name
    
    Returns:
        Tuple: (path_list, total_distance)
    """
    
    # Edge case: Same city
    if start == end:
        return [start], 0
    
    # Edge case: City not in graph
    if start not in graph or end not in graph:
        return [], -1
    
    # Initialize distances dictionary
    # distances[city] = shortest distance from start to city
    distances = {city: float('inf') for city in graph}
    distances[start] = 0
    
    # Track the previous city in shortest path (for reconstruction)
    previous = {city: None for city in graph}
    
    # Priority queue: (distance, city)
    # heapq gives us the minimum distance city automatically
    priority_queue = [(0, start)]
    
    # Track visited cities
    visited = set()
    
    # MAIN LOOP: Process cities in order of distance
    while priority_queue:
        # Pop city with minimum distance
        current_distance, current_city = heapq.heappop(priority_queue)
        
        # Skip if already visited
        if current_city in visited:
            continue
        
        visited.add(current_city)
        
        # Early termination: if we reached destination, we're done
        # (all remaining paths will be longer due to greedy property)
        if current_city == end:
            break
        
        # RELAXATION STEP: Check all neighbors
        for neighbor, weight in graph[current_city]:
            if neighbor in visited:
                continue
            
            # Calculate distance through current city
            new_distance = current_distance + weight
            
            # If we found a shorter path to neighbor, update it
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_city
                heapq.heappush(priority_queue, (new_distance, neighbor))
    
    # PATH RECONSTRUCTION: Backtrack from end to start using previous[]
    path = []
    current = end
    
    while current is not None:
        path.append(current)
        current = previous[current]
    
    path.reverse()  # Reverse to get start -> end order
    
    # Check if path exists (if start is not in path, no connection)
    if path[0] != start:
        return [], -1
    
    return path, distances[end]
