
from collections import defaultdict

graph = defaultdict(list)

# Graph from question
graph['A'].append(('B', 9))
graph['A'].append(('C', 4))
graph['B'].append(('C', 10))
graph['B'].append(('D', 2))
graph['C'].append(('D', 2))
graph['B'].append(('E', 3))
graph['C'].append(('E', 11))
graph['D'].append(('E', 2))

nodes = ['A','B','C','D','E']

def topological_sort():
    visited = set()
    stack = []

    def dfs(node):
        visited.add(node)
        for neigh,_ in graph[node]:
            if neigh not in visited:
                dfs(neigh)
        stack.append(node)

    for n in nodes:
        if n not in visited:
            dfs(n)

    return stack[::-1]

def shortest_path(source):
    order = topological_sort()
    dist = {n: float('inf') for n in nodes}
    dist[source] = 0

    for u in order:
        for v,w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    return dist

result = shortest_path('A')

print("Shortest Distance from A")
print("------------------------")
print("Node\tDistance")

with open("dag_shortest_path_results.txt", "w") as f:
    f.write("Node\tDistance\n")
    for n in result:
        print(n, "\t", result[n])
        f.write(f"{n}\t{result[n]}\n")

print("\nSaved to dag_shortest_path_results.txt")
