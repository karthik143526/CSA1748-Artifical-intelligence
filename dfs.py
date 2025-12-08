# Graph represented as adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}
def dfs(start):
    visited = set()
    stack = [start]
    while stack:
        node = stack.pop()     
        if node not in visited:
            print(node, end=" ")
            visited.add(node)
            for neighbour in reversed(graph[node]):
                if neighbour not in visited:
                    stack.append(neighbour)
print("DFS Traversal:")
dfs('A')
