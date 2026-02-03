graphh = {
    "a" :["b","c"],
    "b":["c","a"],
    "c":["a","b","d","e"],
    "d":["c"],
    "e":["c"],
    }

def bfs(graph,start):
    visited = set()
    queue = [start]
    while queue:
        node = queue.pop(0)
        if node not in visited:
            print(node)
            visited.add(node)
            for thingingies in graph[node]:
                queue.append(thingingies)

bfs(graphh,"a")
print("\n\n\n\n")
bfs(graphh,"d")
