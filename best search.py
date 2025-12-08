from collections import deque
def bfs(graph,start):
    visited=set()
    queue=deque([start])
    print("BFS traversal")
    while queue:
        node=queue.popleft()
        if node not in visited:
            print(node,end=" ")
            visited.add(node)
            for neighbor  in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
graph={
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E','F'],
    'D': [],
    'E': [],
    'F': []
}

