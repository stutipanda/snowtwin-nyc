# src/metrics.py
import networkx as nx
from .routing import shortest_route

def blocked_road_count(G: nx.Graph) -> int:
    return sum(1 for _, _, d in G.edges(data=True) if d["blocked"])

def reachable_hospitals(G: nx.Graph, depot: str, hospitals: list[str]) -> tuple[int, dict]:
    """
    Returns (count, routes_dict)
    routes_dict: hospital -> path or None
    """
    routes = {}
    count = 0
    for h in hospitals:
        path = shortest_route(G, depot, h)
        routes[h] = path
        if path is not None:
            count += 1
    return count, routes
