import streamlit as st
import copy

from src.config import MANHATTAN_BBOX, DEFAULT_STEPS
from src.graph_builder_osm import build_manhattan_graph
from src.simulation import Weather, simulate
from src.routing import plan_plow_route, apply_plow
from src.metrics import blocked_road_count, reachable_hospitals
from src.visualization import draw_graph_osm
from src.utils_osm import nearest_node

st.set_page_config(page_title="SnowTwin NYC (Manhattan)", layout="wide")

st.title("❄️ SnowTwin NYC — Manhattan Digital Twin (Real Map)")
st.caption("Simulate heavy snowfall impacts and generate plow routes to keep hospitals reachable (OSM-based).")

# ---- Initialize graph ----
if "base_graph" not in st.session_state:
    with st.spinner("Downloading Manhattan road network from OpenStreetMap..."):
        G = build_manhattan_graph(MANHATTAN_BBOX)
    st.session_state.base_graph = G

if "graph" not in st.session_state:
    st.session_state.graph = copy.deepcopy(st.session_state.base_graph)

# ---- Pick critical nodes (lat/lon within bbox) ----
# You can change these later. These are rough points in Midtown Manhattan.

# Depot near West Side
DEPOT = nearest_node(st.session_state.graph, lat=40.775, lon=-73.995)

# Hospitals (example points)
HOSP_A = nearest_node(st.session_state.graph, lat=40.788, lon=-73.953)   # near UES
HOSP_B = nearest_node(st.session_state.graph, lat=40.770, lon=-73.982)   # Midtown-ish
HOSPITALS = [HOSP_A, HOSP_B]

# Shelter node (optional)
SHELTER = nearest_node(st.session_state.graph, lat=40.792, lon=-73.975)

special_nodes = {
    DEPOT: {"label": "DEPOT", "color": "purple"},
    HOSP_A: {"label": "HOSP A", "color": "blue"},
    HOSP_B: {"label": "HOSP B", "color": "blue"},
    SHELTER: {"label": "SHELTER", "color": "magenta"},
}

# ---- Sidebar controls ----
st.sidebar.header("🌨️ Scenario Controls")
snowfall_rate = st.sidebar.slider("Snowfall intensity", 0.0, 1.0, 0.8, 0.05)
temperature = st.sidebar.slider("Temperature (°C)", -15.0, 5.0, -6.0, 0.5)
wind = st.sidebar.slider("Wind (0..1)", 0.0, 1.0, 0.4, 0.05)
steps = st.sidebar.slider("Time horizon (steps of 10 min)", 1, 60, DEFAULT_STEPS)

colA, colB, colC = st.sidebar.columns(3)
run_btn = colA.button("Run")
plow_btn = colB.button("Plow Plan")
reset_btn = colC.button("Reset")

# ---- Actions ----
if reset_btn:
    st.session_state.graph = copy.deepcopy(st.session_state.base_graph)

if run_btn:
    w = Weather(snowfall_rate=snowfall_rate, temperature_c=temperature, wind=wind)
    simulate(st.session_state.graph, w, steps)

route_edges = []
if plow_btn:
    route_edges = plan_plow_route(st.session_state.graph, DEPOT, HOSPITALS)
    apply_plow(st.session_state.graph, route_edges)

# ---- Metrics ----
G_now = st.session_state.graph
blocked = blocked_road_count(G_now)
reach_count, routes = reachable_hospitals(G_now, DEPOT, HOSPITALS)

m1, m2, m3 = st.columns(3)
m1.metric("🚧 Blocked roads", blocked)
m2.metric("🏥 Hospitals reachable", f"{reach_count}/{len(HOSPITALS)}")
m3.metric("🧠 Twin status", "Simulated" if (run_btn or plow_btn) else "Ready")

# ---- Visualization ----
left, right = st.columns([2, 1])

with left:
    fig = draw_graph_osm(
        G_now,
        title="Manhattan road passability (green=good → red=bad)",
        highlight_edges=route_edges,
        special_nodes=special_nodes,
    )
    st.pyplot(fig)

with right:
    st.subheader("📌 Recommended Actions")
    if route_edges:
        st.success(f"Plow route created: clearing {len(route_edges)} critical edges.")
    else:
        st.info("Click **Run** to simulate snow. Click **Plow Plan** to generate route.")

    st.subheader("🚑 Emergency Routes")
    for i, h in enumerate(HOSPITALS):
        path = routes.get(h)
        if path:
            st.write(f"✅ Hospital {i+1}: route length {len(path)-1} segments")
        else:
            st.write(f"❌ Hospital {i+1}: no safe route found")

    st.subheader("💡 Notes")
    st.write("- This twin uses real OSM roads for Manhattan.")
    st.write("- Next upgrade: show uncertainty + sensor coverage + salt budget (SDG 12).")
