import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

def build_graph():
    G = nx.DiGraph()

    terminals = ['Термінал 1', 'Термінал 2']
    warehouses = ['Склад 1', 'Склад 2', 'Склад 3', 'Склад 4']
    shops = [f'Магазин {i}' for i in range(1, 15)]
    G.add_nodes_from(terminals + warehouses + shops)

    edges = [
        ('Термінал 1', 'Склад 1', 25),
        ('Термінал 1', 'Склад 2', 20),
        ('Термінал 1', 'Склад 3', 15),
        ('Термінал 2', 'Склад 3', 15),
        ('Термінал 2', 'Склад 4', 30),
        ('Термінал 2', 'Склад 2', 10),
        ('Склад 1', 'Магазин 1', 15),
        ('Склад 1', 'Магазин 2', 10),
        ('Склад 1', 'Магазин 3', 20),
        ('Склад 2', 'Магазин 4', 15),
        ('Склад 2', 'Магазин 5', 10),
        ('Склад 2', 'Магазин 6', 25),
        ('Склад 3', 'Магазин 7', 20),
        ('Склад 3', 'Магазин 8', 15),
        ('Склад 3', 'Магазин 9', 10),
        ('Склад 4', 'Магазин 10', 20),
        ('Склад 4', 'Магазин 11', 10),
        ('Склад 4', 'Магазин 12', 15),
        ('Склад 4', 'Магазин 13', 5),
        ('Склад 4', 'Магазин 14', 10),
    ]

    for u, v, c in edges:
        G.add_edge(u, v, capacity=c, flow=0)

    return G, terminals, warehouses, shops


def edmonds_karp(G, source_nodes, sink_nodes):
    G.add_node('S')
    G.add_node('T')

    for s in source_nodes:
        total_out = sum(G[s][nbr]['capacity'] for nbr in G.successors(s))
        G.add_edge('S', s, capacity=total_out, flow=0)

    for t in sink_nodes:
        total_in = sum(G[p][t]['capacity'] for p in G.predecessors(t))
        G.add_edge(t, 'T', capacity=total_in, flow=0)

    parent = {}
    max_flow = 0

    def bfs():
        visited = {node: False for node in G.nodes()}
        queue = deque(['S'])
        visited['S'] = True
        parent.clear()

        while queue:
            u = queue.popleft()
            for v in G.successors(u):
                residual = G[u][v]['capacity'] - G[u][v]['flow']
                if residual > 0 and not visited[v]:
                    parent[v] = u
                    visited[v] = True
                    if v == 'T':
                        return True
                    queue.append(v)
        return False

    while bfs():
        v = 'T'
        path_flow = float('inf')
        while v != 'S':
            u = parent[v]
            path_flow = min(path_flow, G[u][v]['capacity'] - G[u][v]['flow'])
            v = u

        v = 'T'
        while v != 'S':
            u = parent[v]
            G[u][v]['flow'] += path_flow
            if not G.has_edge(v, u):
                G.add_edge(v, u, capacity=0, flow=0)
            G[v][u]['flow'] -= path_flow
            v = u

        max_flow += path_flow

    return max_flow


def draw_network(G, title="Логістична мережа"):
    plt.figure(figsize=(8, 10))

    pos = {
        'Магазин 1': (-3, 6),
        'Магазин 2': (-2, 6),
        'Магазин 3': (-1, 6),
        'Магазин 4': (1, 6),
        'Магазин 5': (2, 6),
        'Магазин 6': (3, 6),

        'Склад 1': (-1.5, 4.5),
        'Склад 2': (1.5, 4.5),

        'Термінал 1': (-1, 3),
        'Термінал 2': (1, 3),
        
        'Склад 3': (-1.5, 1.5),
        'Склад 4': (1.5, 1.5),

        'Магазин 7': (-3, 0),
        'Магазин 8': (-2, 0),
        'Магазин 9': (-1, 0),
        'Магазин 10': (1, 0),
        'Магазин 11': (2, 0),
        'Магазин 12': (3, 0),
        'Магазин 13': (4, 0),
        'Магазин 14': (5, 0),
    }

    
    H = G.copy()
    if 'S' in H.nodes:
        H.remove_node('S')
    if 'T' in H.nodes:
        H.remove_node('T')

    edge_labels = {(u, v): f"{d['flow']}/{d['capacity']}" for u, v, d in H.edges(data=True)}

    nx.draw_networkx_nodes(H, pos, node_color='skyblue', node_size=1400)
    nx.draw_networkx_edges(H, pos, arrowstyle='-|>', arrowsize=15, connectionstyle='arc3,rad=0.1')
    nx.draw_networkx_labels(H, pos, font_size=9)
    nx.draw_networkx_edge_labels(H, pos, edge_labels=edge_labels, font_color='black', font_size=8)

    plt.title(title, fontsize=12)
    plt.axis('off')
    plt.tight_layout()
    plt.show()


def main():
    G, terminals, warehouses, shops = build_graph()
    max_flow = edmonds_karp(G, terminals, shops)
    print(f"Максимальний потік у мережі: {max_flow} одиниць")
    draw_network(G)

if __name__ == "__main__":
    main()
