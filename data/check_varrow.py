"""Check that Varrow's figures agree with each other and with the interface."""
import json
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parent.parent
v = json.loads((root / "data/varrow.json").read_text())
s, shown = v["monterrey_shipments"], v["figures_the_interface_shows"]
days = (date.fromisoformat(s["records_to"]) - date.fromisoformat(s["records_from"])).days + 1
road = s["by_route"]["laredo_highway"]
events = {e["id"]: e for e in v["invented_events"]}
stock = next(x for x in v["sites"] if x["id"] == "san-antonio")["sensor_stock_days"]
brief = (root / "design/screens/Brief.dc.html").read_text()
ask = (root / "design/screens/Ask.dc.html").read_text()
trip = next(t for t in v["trips"] if t["id"] == "monterrey-line")

checks = {
    "routes add up to all shipments": sum(s["by_route"].values()) == shown["shipments"],
    "highway shipments match": road == shown["by_laredo_highway"],
    "highway share by shipments": round(100 * road / shown["shipments"]) == shown["share_by_laredo_highway_percent"],
    "highway share by sensors": round(100 * s["sensors_by_laredo_highway"] / s["sensors_all_routes"]) == shown["share_by_laredo_highway_percent"],
    "sensors delayed per day": s["sensors_by_laredo_highway"] / days == shown["sensors_delayed_per_day"],
    "records stop before the course date": s["records_to"] < v["course_date"],
    "the wrong figure changes the decision": events["blockade-2025"]["days_closed"] < stock < events["blockade-2025"]["wrong_figure_planted"],
    "the Brief screen shows the same figures": all(t in brief for t in ("45%", "71%", "2,100", "412 shipments", "293 left")),
    "the Ask screen shows the same trip": f"{trip['people']} engineers" in ask,
}
for name, ok in checks.items():
    print("ok  " if ok else "FAIL", name)
raise SystemExit(not all(checks.values()))
