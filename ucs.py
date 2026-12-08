
import heapq

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [],
    'E': [('F', 1)],
    'F': []
}

def ucs(start, goal):
    queue = [(0, start)]
    visited = set()

    while queue:
        cost, node = heapq.heappop(queue)
        
        if node == goal:
            print("Minimum Cost:", cost)
            return

        if node not in visited:
            visited.add(node)

            for neighbour, weight in graph[node]:
                heapq.heappush(queue, (cost + weight, neighbour))

ucs('A', 'F')
