import os
import pickle
import random
import networkx as nx
import osmnx as ox

# --- OSMnx settings to prevent endless hangs ---
ox.settings.use_cache = True
ox.settings.log_console = True
ox.settings.requests_timeout = 60
ox.settings.overpass_rate_limit = True

# Optional: If Overpass is slow/504, switch endpoint (uncomment 1)
# ox.settings.overpass_url = "https://overpass.kumi.systems/api/interpreter"
# ox.settings.overpass_url = "https://overpass.openstreetmap.fr/api/interpreter"

CACHE_FILE = "manhattan_graph.pkl"


def build_manhattan_graph(bbox: dict, seed: int = 42) -> nx.Graph:
    """
    Builds a drivable road network graph for a bbox in Manhattan using OpenStreetMap.

    bbox dict keys:
      - north (lat)
      - south (lat)
      - east  (lon)
      - west  (lon)

    Returns:
      networkx.Graph (undirected) with initialized edge attributes used by your twin:
        length, kind, priority, traffic, slope
        snow_depth, ice_risk, passability, blocked
    """
    random.seed(seed)

    # 1) Load from local cache if available (fast)
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "rb") as f:
            return pickle.load(f)

    # 2) Extract bbox
    north = bbox["north"]
    south = bbox["south"]
    east = bbox["east"]
    west = bbox["west"]

    # 3) IMPORTANT: Correct bbox order for OSMnx is (west, south, east, north)
    bbox_tuple = (west, south, east, north)

    # 4) Download OSM road network
    # NOTE: Some OSMnx versions already return simplified graphs.
    G = ox.graph_from_bbox(bbox_tuple, network_type="drive")

    # 5) Simplify ONLY if not already simplified
    if not G.graph.get("simplified", False):
        G = ox.simplify_graph(G)

    # 6) Convert to undirected in a version-safe way (no utils_graph dependency)
    Gu = nx.Graph(G)

    # 7) Initialize edge attributes + snow state
    for u, v, data in Gu.edges(data=True):
        length = float(data.get("length", 1.0))

        highway = data.get("highway", "road")
        if isinstance(highway, list):
            highway = highway[0]

        # Priority proxy based on highway type
        priority = 0.6
        if highway in ["motorway", "trunk", "primary"]:
            priority = 1.0
        elif highway in ["secondary", "tertiary"]:
            priority = 0.85
        elif highway in ["residential", "living_street"]:
            priority = 0.65

        # Traffic proxy (since we don't have real traffic)
        traffic = random.uniform(0.3, 1.0) if priority > 0.8 else random.uniform(0.1, 0.7)

        # Slope proxy (small)
        slope = random.uniform(0.0, 0.25)

        # Store attributes
        data["kind"] = str(highway)
        data["length"] = length
        data["priority"] = priority
        data["traffic"] = traffic
        data["slope"] = slope

        # Snow simulation state
        data["snow_depth"] = 0.0
        data["ice_risk"] = 0.0
        data["passability"] = 1.0
        data["blocked"] = False

    # 8) Save cache for instant future loads
    with open(CACHE_FILE, "wb") as f:
        pickle.dump(Gu, f)

    return Gu
