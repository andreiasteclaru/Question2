import networkx as nx
import matplotlib.pyplot as plt



# Minimum Spanning Tree using Kruskal's Algorithm

def MyMinimumSpanningTree(Graph) -> nx.Graph:
    print("Running Kruskal's Minimum Spanning Tree Algorithm")
 

    mst = nx.Graph()
    mst.add_nodes_from(Graph.nodes)

    # Sort edges by weight
    edges = sorted(Graph.edges(data=True), key=lambda x: x[2]['weight'])

    print("\nEdges sorted by weight:")
    for u, v, data in edges:
        print(f"{u} -- {v} (weight = {data['weight']})")

    # Union-Find data structure
    parent = {node: node for node in Graph.nodes}

    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]

    def union(u, v):
        root_u = find(u)
        root_v = find(v)
        parent[root_v] = root_u

    print("\nStep-by-step MST construction:")
    for u, v, data in edges:
        if find(u) != find(v):
            mst.add_edge(u, v, weight=data['weight'])
            union(u, v)
            print(f"Added edge {u} -- {v} (weight = {data['weight']})")
        else:
            print(f"Skipped edge {u} -- {v} (cycle detected)")

    return mst



# Function to draw graphs

def draw_graph(G, title):
    pos = nx.spring_layout(G, seed=1)
    edge_labels = nx.get_edge_attributes(G, 'weight')

    plt.figure()
    nx.draw(G, pos, with_labels=True, node_color='lightblue',
            node_size=1500, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title(title)
    plt.show()


# GRAPH 1 (6 nodes, 10 edges)

G1 = nx.Graph()
G1.add_weighted_edges_from([
    (1, 2, 4),
    (1, 3, 3),
    (1, 4, 2),
    (2, 3, 1),
    (2, 5, 5),
    (3, 4, 4),
    (3, 5, 6),
    (4, 5, 7),
    (4, 6, 8),
    (5, 6, 9)
])

draw_graph(G1, "Original Graph 1")
mst1 = MyMinimumSpanningTree(G1)
draw_graph(mst1, "MST of Graph 1")



# GRAPH 2 (5 nodes, 8 edges)

G2 = nx.Graph()
G2.add_weighted_edges_from([
    ('A', 'B', 2),
    ('A', 'C', 3),
    ('A', 'D', 1),
    ('B', 'C', 4),
    ('B', 'E', 5),
    ('C', 'D', 6),
    ('C', 'E', 7),
    ('D', 'E', 8)
])

draw_graph(G2, "Original Graph 2")
mst2 = MyMinimumSpanningTree(G2)
draw_graph(mst2, "MST of Graph 2")



# GRAPH 3 (5 nodes, 8 edges)

G3 = nx.Graph()
G3.add_weighted_edges_from([
    (10, 20, 1),
    (10, 30, 5),
    (20, 30, 2),
    (20, 40, 4),
    (30, 40, 3),
    (30, 50, 6),
    (40, 50, 7),
    (10, 50, 8)
])

draw_graph(G3, "Original Graph 3")
mst3 = MyMinimumSpanningTree(G3)
draw_graph(mst3, "MST of Graph 3")



