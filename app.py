import streamlit as st
import pandas as pd
import json
import os

# Page setup
st.set_page_config(page_title="Operation COMEBACK Tracker", page_icon="🚀", layout="wide")

DATA_FILE = "progress.json"

# 1. Roadmap Data (Add the rest of your 30 days here)
roadmap = [
    {"id": "pre-1", "phase": "Pre-Session", "date": "Dec 24", "title": "Environment Setup", "task": "Install Excel ToolPak, SQL, Power BI Desktop, and VS Code with Python.", "target": 1.5},
    {"id": "pre-2", "phase": "Pre-Session", "date": "Dec 25", "title": "Statistics Refresher", "task": "Review Mean, Median, Mode, Variance, SD, and Normal Distribution.", "target": 1.5},
    {"id": "day-1", "phase": "Phase 1: Excel & Stats", "date": "Jan 1", "title": "Data Cleaning & Lookups", "task": "Clean a messy dataset using TRIM, TEXTSPLIT, FILTER, UNIQUE, and XLOOKUP.", "target": 3.0},
    {"id": "day-2", "phase": "Phase 1: Excel & Stats", "date": "Jan 2", "title": "Power Query (ETL)", "task": "Unpivot columns, handle nulls, merge queries, and build a refreshable pipeline.", "target": 3.0},
    {"id": "day-8", "phase": "Phase 2: SQL", "date": "Jan 8", "title": "Deep Joins & Sets", "task": "Master INNER, LEFT, RIGHT, FULL OUTER, SELF joins, UNION, and EXCEPT.", "target": 3.0},
    {"id": "day-15", "phase": "Phase 3: Power BI", "date": "Jan 15", "title": "Data Modeling", "task": "Build a Star Schema with 1-to-many relationships and a dedicated Calendar table.", "target": 3.0},
    {"id": "day-22", "phase": "Phase 4: Python & ML", "date": "Jan 22", "title": "Python & Pandas Core", "task": "Master groupby, agg, merge, pivot_table, and handling missing values/outliers.", "target": 3.0},
    {"id": "day-30", "phase": "Phase 5: Integration", "date": "Jan 30", "title": "Portfolio Audit & Mock", "task": "Polish GitHub READMEs, update LinkedIn, and run a 45-min mock interview.", "target": 3.0},
]

# 2. Load & Save Progress Functions
def load_progress():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_progress(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

progress = load_progress()

# 3. Header & Filters
st.title("🚀 Operation COMEBACK: 30-Day Analytics Sprint")
st.caption("Jan 1 – Jan 30, 2027 • 3 Hours/Day • Auto-saved to `progress.json`")

col_search, col_phase = st.columns([2, 1])
search = col_search.text_input("🔍 Search topic or skill...", placeholder="e.g., SQL, DAX, XLOOKUP")
phases = ["All"] + list(dict.fromkeys([r["phase"] for r in roadmap]))
selected_phase = col_phase.selectbox("Filter by Phase", phases)

# 4. Calculate Live KPIs
total_tasks = len(roadmap)
done_count = sum(1 for r in roadmap if progress.get(r["id"], {}).get("done", False))
total_hours = sum(progress.get(r["id"], {}).get("hours", 0.0) for r in roadmap)
pct = int((done_count / total_tasks) * 100) if total_tasks else 0

k1, k2, k3 = st.columns(3)
k1.metric("Overall Progress", f"{pct}%")
k2.metric("Tasks Completed", f"{done_count} / {total_tasks}")
k3.metric("Total Hours Logged", f"{total_hours:.1f} hrs")
st.progress(pct / 100)

st.divider()

# 5. Render Daily Checklist Cards
for item in roadmap:
    # Apply filters
    if selected_phase != "All" and item["phase"] != selected_phase:
        continue
    if search and search.lower() not in (item["title"] + " " + item["task"]).lower():
        continue

    item_id = item["id"]
    current = progress.get(item_id, {"done": False, "hours": 0.0, "note": ""})

    with st.container(border=True):
        c1, c2, c3 = st.columns([0.5, 4, 1.5])
        
        done = c1.checkbox("Done", value=current["done"], key=f"chk_{item_id}", label_visibility="collapsed")
        with c2:
            title_display = f"~~**{item['date']} — {item['title']}**~~" if done else f"**{item['date']} — {item['title']}**"
            st.markdown(f"{title_display}  `{item['phase']}`")
            st.caption(item["task"])
        hours = c3.number_input("Hours", min_value=0.0, max_value=12.0, step=0.5, value=float(current["hours"]), key=f"hrs_{item_id}")
        note = st.text_input("Daily Note / GitHub Link", value=current["note"], key=f"note_{item_id}", placeholder="Add key takeaway or link...")

        # Save automatically if anything changed
        if done != current["done"] or hours != current["hours"] or note != current["note"]:
            progress[item_id] = {"done": done, "hours": hours, "note": note}
            save_progress(progress)
            st.rerun()
