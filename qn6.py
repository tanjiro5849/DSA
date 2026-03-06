import heapq
import math
from collections import defaultdict, deque

# Part 1: Safest Path
def safest_path_dijkstra(graph_prob, source):
    INF = float('inf')
    dist = {node: INF for node in graph_prob}
    prev = {node: None for node in graph_prob}
    dist[source] = 0.0
    pq = [(0.0, source)]
    while pq:
        d_u, u = heapq.heappop(pq)
        if d_u > dist[u]:
            continue
        for v, p_e in graph_prob[u]:
            w = -math.log(p_e)
            new_d = dist[u] + w
            if new_d < dist[v]:
                dist[v] = new_d
                prev[v] = u
                heapq.heappush(pq, (new_d, v))
    return dist, prev

GRAPH_PROB = {
    'KTM': [('JA', 0.90), ('JB', 0.80)],
    'JA':  [('KTM', 0.90), ('PH', 0.95), ('BS', 0.70)],
    'JB':  [('KTM', 0.80), ('JA', 0.60), ('BS', 0.90)],
    'PH':  [('JA', 0.95), ('BS', 0.85)],
    'BS':  [('JA', 0.70), ('JB', 0.90), ('PH', 0.85)],
}

dist, _ = safest_path_dijkstra(GRAPH_PROB, 'KTM')
for dest in ['JA', 'JB', 'PH', 'BS']:
    safety = math.exp(-dist[dest])
    print(f"KTM->{dest}: safety={safety:.4f}")

# Part 2: Maximum Flow (Edmonds-Karp)
def edmonds_karp(graph, source, sink):
    residual = defaultdict(lambda: defaultdict(int))
    for u in graph:
        for v, cap in graph[u].items():
            residual[u][v] += cap
    max_flow = 0
    while True:
        parent = {source: None}
        queue = deque([source])
        while queue and sink not in parent:
            u = queue.popleft()
            for v in residual[u]:
                if v not in parent and residual[u][v] > 0:
                    parent[v] = u
                    queue.append(v)
        if sink not in parent:
            break
        path_flow = float('inf')
        node = sink
        while node != source:
            prev = parent[node]
            path_flow = min(path_flow, residual[prev][node])
            node = prev
        node = sink
        while node != source:
            prev = parent[node]
            residual[prev][node] -= path_flow
            residual[node][prev] += path_flow
            node = prev
        max_flow += path_flow
    return max_flow

CAPACITY_GRAPH = {
    'KTM': {'JA': 10, 'JB': 15},
    'JA':  {'KTM': 10, 'PH': 8, 'BS': 5},
    'JB':  {'KTM': 15, 'JA': 4, 'BS': 12},
    'PH':  {'JA': 8, 'BS': 6},
    'BS':  {'JA': 5, 'JB': 12, 'PH': 6},
}

result = edmonds_karp(CAPACITY_GRAPH, 'KTM', 'BS')
print(f"Max trucks/hour: {result}")
print(f"Verified: {result == 23}")