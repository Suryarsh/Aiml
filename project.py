import heapq

def greedy_best_first(graph, start, goal, heuristic):
    visited = set()
    priority_queue = [(heuristic[start], start)]

    while priority_queue:
        h, node = heapq.heappop(priority_queue)

        if node == goal:
            return "Goal Found"

        if node not in visited:
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(priority_queue, (heuristic[neighbor], neighbor))

    return "No path found"


# Graph (no weights needed here)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Heuristic values (estimated distance to goal)
heuristic = {
    'A': 5,
    'B': 3,
    'C': 4,
    'D': 6,
    'E': 2,
    'F': 0
}

start = 'A'
goal = 'F'

result = greedy_best_first(graph, start, goal, heuristic)
print(result)
