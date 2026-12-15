from dijkstra import dijkstra_array, dijkstra_heap
from bellman_ford import bellman_ford, build_adj

edges = [(0, 1, 2), (0, 2, 3), (2, 1, -2), (1, 3, 1)]
n = 4
adj = build_adj(n, edges)

d_arr, _ = dijkstra_array(n, adj, 0)
d_heap, _ = dijkstra_heap(n, adj, 0)
d_bf, _, neg = bellman_ford(n, adj, 0)

print("Dijkstra (mang):", d_arr)
print("Dijkstra (heap):", d_heap)
print("Bellman-Ford   :", d_bf)