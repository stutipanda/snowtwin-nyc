# src/routing.py
import networkx as nx
from .config import PLOW_CLEAR_FACTOR

def make_weighted_graph(G: nx.Graph) -> nx.Graph:
    """
    Create a weighted view where risky/blocked roads cost more.
    """
    H = nx.Graph()
    H.add_nodes_from(G.nodes(data=True))
    for u, v, data in G.edges(data=True):
        # Blocked edges are heavily penalized (not removed)
        penalty = 50.0 if data["blocked"] else 1.0
        # Risk penalty: low passability => higher weight
        risk_penalty = 1.0 + (1.0 - data["passability"]) * 8.0
        w = data["length"] * penalty * risk_penalty
        H.add_edge(u, v, weight=w, **data)
    return H

def shortest_route(G: nx.Graph, start: str, goal: str):
    H = make_weighted_graph(G)
    try:
        path = nx.shortest_path(H, start, goal, weight="weight")
        return path
    except nx.NetworkXNoPath:
        return None

def edges_from_path(path):
    if not path or len(path) < 2:
        return []
    return list(zip(path[:-1], path[1:]))

def plan_plow_route(G: nx.Graph, depot: str, hospitals: list[str]):
    """
    Simple but effective hackathon routing:
    - get shortest path depot->each hospital
    - combine edges
    - output route edges to clear
    """
    all_edges = []
    for h in hospitals:
        p = shortest_route(G, depot, h)
        if p:
            all_edges.extend(edges_from_path(p))

    # remove duplicates, keep order
    seen = set()
    route_edges = []
    for e in all_edges:
        e_sorted = tuple(sorted(e))
        if e_sorted not in seen:
            seen.add(e_sorted)
            route_edges.append(e)

    return route_edges

def apply_plow(G: nx.Graph, route_edges):
    """
    Plow action: reduces snow and ice on the traversed edges.
    """
    for u, v in route_edges:
        if G.has_edge(u, v):
            data = G[u][v]
            data["snow_depth"] *= PLOW_CLEAR_FACTOR
            data["ice_risk"] *= 0.7
            # passability recalculated next simulate step
