edges = []
while True:
  try:
    edges.append(input().strip().split('-'))
  except EOFError:
      break

graph = {}
for edge in edges:
  if edge[0] not in graph:
    graph[edge[0]] = set()
  graph[edge[0]].add(edge[1])
  if edge[1] not in graph:
    graph[edge[1]] = set()
  graph[edge[1]].add(edge[0])

ans = 0
vertexes = list(graph.keys())
for i in range(len(vertexes)):
  for j in range(i + 1, len(vertexes)):
    for k in range(j + 1, len(vertexes)):
      u, v, w = vertexes[i], vertexes[j], vertexes[k]
      if u[0] != 't' and v[0] != 't' and w[0] != 't':
        continue
      if v in graph[u] and w in graph[v] and u in graph[w]:
        ans += 1
print(ans)

