# src/simulation.py
import networkx as nx
from dataclasses import dataclass
from .config import BLOCKED_THRESHOLD, W_SNOW, W_ICE, W_TRAFFIC

@dataclass
class Weather:
    snowfall_rate: float  # 0..1 (scaled)
    temperature_c: float  # Celsius
    wind: float           # 0..1

def init_conditions(G: nx.Graph) -> None:
    for u, v, data in G.edges(data=True):
        data["snow_depth"] = 0.0
        data["ice_risk"] = 0.0
        data["passability"] = 1.0
        data["blocked"] = False

def simulate_step(G: nx.Graph, w: Weather) -> None:
    """
    Update every edge based on snow + ice.
    snowfall_rate: higher means faster snow accumulation
    temperature: below 0 increases ice
    wind: increases drift/icing
    """
    for u, v, data in G.edges(data=True):
        priority = data["priority"]
        slope = data["slope"]
        traffic = data["traffic"]

        # Snow accumulation (priority roads tend to be cleared faster in reality,
        # but our clearing happens through plow action; still we can give minor advantage)
        snow_gain = 0.12 * w.snowfall_rate * (1.0 + 0.4 * w.wind) * (1.0 + slope)
        data["snow_depth"] += snow_gain

        # Ice risk (strongly temp-dependent)
        if w.temperature_c < 0:
            data["ice_risk"] += 0.08 * (abs(w.temperature_c) / 10.0) * (1.0 + 0.3 * w.wind)
        else:
            # melting reduces ice slowly
            data["ice_risk"] *= 0.95

        # Risk model -> passability
        risk = (W_SNOW * data["snow_depth"]) + (W_ICE * data["ice_risk"]) + (W_TRAFFIC * traffic)

        # Slight advantage for priority roads (they are managed more)
        risk = risk / (0.85 + 0.25 * priority)

        passability = max(0.0, 1.0 - risk)
        data["passability"] = passability
        data["blocked"] = passability < BLOCKED_THRESHOLD

def simulate(G: nx.Graph, w: Weather, steps: int) -> None:
    for _ in range(steps):
        simulate_step(G, w)
