# src/graph_builder.py
import networkx as nx
import random

def node_id(r: int, c: int) -> str:
    return f"N{r}_{c}"

def build_grid_graph(rows: int, cols: int, seed: int = 42) -> nx.Graph:
    random.seed(seed)
    G = nx.Graph()

    # Create nodes
    for r in range(rows):
        for c in range(cols):
            G.add_node(node_id(r, c), r=r, c=c)

    # Create edges (roads)
    for r in range(rows):
        for c in range(cols):
            if c + 1 < cols:
                add_road(G, node_id(r, c), node_id(r, c + 1), kind="street")
            if r + 1 < rows:
                add_road(G, node_id(r, c), node_id(r + 1, c), kind="avenue")

    return G

def add_road(G: nx.Graph, a: str, b: str, kind: str):
    # Avenues higher priority than streets (Manhattan-like)
    priority = 1.0 if kind == "avenue" else 0.7

    # length: random small variation
    length = 1.0

    # slope: small random risk
    slope = random.uniform(0.0, 0.25)

    # traffic: avenues generally heavier
    traffic = random.uniform(0.4, 1.0) if kind == "avenue" else random.uniform(0.1, 0.7)

    # Initialize snow state placeholders (filled in init_conditions)
    G.add_edge(
        a, b,
        kind=kind,
        length=length,
        priority=priority,
        slope=slope,
        traffic=traffic,
        snow_depth=0.0,
        ice_risk=0.0,
        passability=1.0,
        blocked=False,
    )
