import math
import networkx as nx

def nearest_node(G: nx.Graph, lat: float, lon: float):
    """
    Find nearest node in graph to (lat, lon) WITHOUT sklearn/osmnx helpers.
    Uses simple haversine distance.
    """
    def haversine(lat1, lon1, lat2, lon2):
        R = 6371000  # meters
        phi1 = math.radians(lat1)
        phi2 = math.radians(lat2)
        dphi = math.radians(lat2 - lat1)
        dlambda = math.radians(lon2 - lon1)

        a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return R * c

    best_node = None
    best_dist = float("inf")

    for n, data in G.nodes(data=True):
        # OSMnx stores node coords as x=lon, y=lat
        n_lon = data.get("x")
        n_lat = data.get("y")
        if n_lon is None or n_lat is None:
            continue

        d = haversine(lat, lon, n_lat, n_lon)
        if d < best_dist:
            best_dist = d
            best_node = n

    return best_node
