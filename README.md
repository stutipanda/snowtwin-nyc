# ❄️ SnowTwin NYC — Manhattan Snowfall Digital Twin (Hackathon MVP)

SnowTwin NYC is a **mini digital twin simulation** of a Manhattan road network that models how **heavy snowfall** affects city mobility and emergency access.

The system simulates:
- snow accumulation + ice risk over time
- road passability (green → yellow → red)
- predicted blocked roads
- **plow route planning** to keep critical access corridors open
- hospital reachability + emergency routing metrics

Built for the **World Engineering Day (WED) Hackathon** theme:
> Smart Engineering for a sustainable future through innovation and digitalisation

---

## 🚀 Features
✅ Real Manhattan road network using **OpenStreetMap (OSMnx)**  
✅ Snowfall simulation (time steps)  
✅ Road risk scoring + blockage prediction  
✅ Plow route recommendation (keeps hospitals reachable)  
✅ Streamlit dashboard visualization

---

## 🧠 What is a Digital Twin?
A **digital twin** is a digital replica of a real-world system (here: Manhattan roads + critical services).  
It enables **"what-if" simulations** under extreme conditions (heavy snowfall) to support decision-making such as:
- where failures will occur first
- which roads to prioritize
- optimal deployment of limited snow-clearing resources

---

## 📍 Demo Scope (Small Scale)
To keep the hackathon demo fast and reliable, we model a **small Manhattan region** (Midtown bounding box) and represent:
- **Depot** (plow station)
- **Hospitals** (critical access nodes)
- **Shelter** (optional critical node)

---

## 🏗️ Tech Stack
- Python
- Streamlit (dashboard)
- NetworkX (graph + routing)
- OSMnx (real NYC road network)
- Matplotlib / NumPy

---

## ⚙️ Installation

### 1) Clone repository
```bash
git clone https://github.com/stutipanda/snowtwin-nyc.git
cd snowtwin-nyc
```

### 2) Create and activate virtual environment
```Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

```Windows (PowerShell)
python -m venv venv
venv\Scripts\activate
```

### 3) Install dependencies
```
pip install streamlit networkx matplotlib numpy pandas osmnx
```
### ▶️ Run the app
```bash
streamlit run app.py
```
Then open:
```
http://localhost:8501
```
## 🎮 How to Use (Demo Flow)

Adjust scenario sliders:

Snowfall intensity

Temperature

Wind

Simulation steps (time horizon)

Click Run
→ roads gradually turn yellow/red as passability drops

Click Plow Plan
→ highlights a recommended plow corridor to maintain critical access

Metrics show:

blocked roads count

hospital reachability score

emergency route availability

## ♻️ Sustainability + SDG Alignment (SDG 12)

SnowTwin NYC supports responsible operations by enabling:

optimized snow-clearing routes (less fuel use)

smarter prioritization (reduced unnecessary salting & wastage)

resilient emergency access under extreme climate events

## 📌 Future Improvements

Salt budget + eco-impact minimization

Sensor placement and uncertainty modelling

Multi-asset twin: power lines + public transport + hospitals

Agentic dispatch system (automated decision engine)

## 📜 License

Copyright (c) 2026 Stuti Panda and Tetyana Dyachenko-Sakunova

All rights reserved.

This repository and its contents are provided for the purpose of participation in the
WFEO Hackathon 2026 (World Engineering Day). No permission is granted to use, copy,
modify, merge, publish, distribute, sublicense, and/or sell copies of the Software
without explicit written permission from the copyright holders.
