from collections import deque
from typing import List, Optional

Graph = List[List[int]]


def shortest_route(graph: Graph, source: int, target: int) -> List[int]:
    seen = [False] * len(graph)
    came_from: List[Optional[int]] = [None] * len(graph)

    frontier = deque([source])
    seen[source] = True

    while frontier:
        node = frontier.popleft()

        if node == target:
            break

        for neighbor in graph[node]:
            if seen[neighbor]:
                continue
            seen[neighbor] = True
            came_from[neighbor] = node
            frontier.append(neighbor)

    if not seen[target]:
        return []

    route = []
    step: Optional[int] = target
    while step is not None:
        route.append(step)
        step = came_from[step]

    return route[::-1]


if __name__ == "__main__":
    graph: Graph = [
        [1, 2],
        [0, 3, 4],
        [0, 5],
        [1],
        [1, 5],
        [2, 4],
    ]

    print("Shortest route:", shortest_route(graph, 0, 5))
