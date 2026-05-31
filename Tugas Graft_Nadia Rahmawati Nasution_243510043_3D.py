import math
import matplotlib.pyplot as plt
import networkx as nx

# Node
vertices = [
    "Rumah", "FAPERTA", "FKIP", "PSIKOLOGI", "FIKOM", "FAI", "HUKUM", "FEB", "FISIPOL", "FKG", "TEKNIK"
]

INF = math.inf
n = len(vertices)

# Adjacency Matrix
adj_matrix = [
# Rmh   FAPERTA FKIP  PSIKO  FIKOM  FAI    HUKUM  FEB    FISIP  FKG  TEKNIK
[0,    25.91,  26.05,25.91, 26.15, 26.15, 25.76,26.00, 25.86, 26.00, 26.20],
[25.91,0,      0.560,0.160, 0.400, 0.400, 0.270,0.550, 0.400, 0.570, 0.550],
[26.05,0.560,  0,    0.450, 0.600, 0.450, 0.290,0.350, 0.240, 0.010, 0.290],
[25.91,0.160,  0.450,0,     0.300, 0.280, 0.150,0.450, 0.280, 0.460, 0.400],
[26.15,0.400,  0.600,0.300, 0,     0.150, 0.400,0.350, 0.550, 0.610, 0.410],
[26.15,0.400,  0.450,0.280, 0.150, 0,     0.400,0.180, 0.450, 0.460, 0.250],
[25.76,0.270,  0.290,0.150, 0.400, 0.400, 0,    0.300, 0.130, 0.300, 0.550],
[26.00,0.550,  0.350,0.450, 0.350, 0.180, 0.300,0,     0.270, 0.360, 0.400],
[25.86,0.400,  0.240,0.280, 0.550, 0.450, 0.130,0.270, 0,     0.250, 0.650],
[26.00,0.570,  0.010,0.460, 0.610, 0.460, 0.300,0.360, 0.250, 0,     0.400],
[26.20,0.550,  0.290,0.400, 0.410, 0.250, 0.550,0.400, 0.650, 0.400, 0]
]

# Agoritma Dijkstranya
def dijkstra(adj, start):
    dist = [INF] * n
    visited = [False] * n
    prev = [-1] * n

    dist[start] = 0

    for _ in range(n):
        u = -1
        min_dist = INF
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                u = i

        if u == -1:
            break

        visited[u] = True

        for v in range(n):
            if not visited[v] and adj[u][v] != INF:
                if dist[u] + adj[u][v] < dist[v]:
                    dist[v] = dist[u] + adj[u][v]
                    prev[v] = u

    return dist, prev

# Menghitung Jalur Terpendeknya
start = vertices.index("Rumah")
target = vertices.index("TEKNIK")

dist, prev = dijkstra(adj_matrix, start)

path = []
i = target
while i != -1:
    path.append(vertices[i])
    i = prev[i]
path.reverse()

print("Jalur terpendek Rumah → Fakultas Teknik:")
print(" -> ".join(path))
print("Total jarak:", round(dist[target], 3), "km")

# Pembuatan Graft
G = nx.Graph()

for i in range(n):
    for j in range(i + 1, n):
        if adj_matrix[i][j] != 0 and adj_matrix[i][j] != INF:
            G.add_edge(vertices[i], vertices[j], weight=adj_matrix[i][j])

pos = nx.spring_layout(G, seed=42)

plt.figure(figsize=(13, 10))
nx.draw(G, pos, with_labels=True, node_size=2000, node_color="#AED6F1")

edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(
    G, pos,
    edge_labels={k: round(v, 2) for k, v in edge_labels.items()},
    font_size=8
)

# Mencari Jalur Terpendek
path_edges = list(zip(path, path[1:]))
nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color="red", width=3)

plt.title("Graf Jalur Terpendek Rumah → Fakultas Teknik")
plt.show()
