# src/visualization.py
import matplotlib.pyplot as plt
import networkx as nx

def draw_graph_osm(G: nx.Graph, title: str = "", highlight_edges=None, special_nodes=None):
    """
    Draws OSM road graph using node x/y coordinates (lon/lat projected values).
    Colors roads by passability.
    """
    pos = {n: (G.nodes[n]["x"], G.nodes[n]["y"]) for n in G.nodes()}

    # Edge colors
    edge_colors = []
    for u, v, data in G.edges(data=True):
        p = data.get("passability", 1.0)
        if p >= 0.7:
            edge_colors.append("green")
        elif p >= 0.4:
            edge_colors.append("orange")
        else:
            edge_colors.append("red")

    fig = plt.figure(figsize=(10, 8))
    ax = plt.gca()
    ax.set_title(title)

    nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=1.5, alpha=0.9)

    # Special nodes only (don’t draw all nodes – too dense)
    if special_nodes:
        for node, info in special_nodes.items():
            nx.draw_networkx_nodes(
                G, pos,
                nodelist=[node],
                node_size=120,
                node_color=info.get("color", "blue")
            )
            nx.draw_networkx_labels(G, pos, labels={node: info.get("label", "")}, font_size=8)

    # Highlight route edges
    if highlight_edges:
        nx.draw_networkx_edges(G, pos, edgelist=highlight_edges, width=4, alpha=0.85)

    ax.axis("off")
    return fig
