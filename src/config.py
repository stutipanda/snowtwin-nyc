# src/config.py

# --- Manhattan Bounding Box (Midtown/Upper East-West) ---
# roughly: 59th St to 96th St
# west=-74.02 east=-73.94 south=40.764 north=40.800

MANHATTAN_BBOX = {
    "north": 40.7700,
    "south": 40.7550,
    "east": -73.9700,
    "west": -73.9950
}

# Simulation
TIME_STEP_MIN = 10
DEFAULT_STEPS = 36

# Thresholds
BLOCKED_THRESHOLD = 0.30
PLOW_CLEAR_FACTOR = 0.25

# Weights for risk model
W_SNOW = 0.6
W_ICE = 0.35
W_TRAFFIC = 0.05
