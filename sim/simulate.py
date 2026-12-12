"""
Agentic commerce scenario simulator for a fictional multi-brand Gulf retailer.

ALL DATA IS SYNTHETIC. "Oasis Retail Group" is a made-up company. Every
parameter below is an assumption chosen to be plausible, not a measurement.
Change them in assumptions.json and re-run. The point is the shape of the
trade-offs, not the exact numbers.

Pure standard library. Run:  python3 sim/simulate.py
"""
import json, math, random, statistics, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = json.loads((ROOT / "sim" / "assumptions.json").read_text())
RUNS = A["runs"]
random.seed(A["seed"])


def tri(lo, mode, hi):
    return random.triangular(lo, hi, mode)


def adoption_curve(month, start, end):
    """Logistic ramp of the share of digital shoppers who shop through a personal agent."""
    mid, k = 6.5, 0.55
    s = 1 / (1 + math.exp(-k * (month - mid)))
    s0 = 1 / (1 + math.exp(-k * (1 - mid)))
    s1 = 1 / (1 + math.exp(-k * (12 - mid)))
    return start + (end - start) * (s - s0) / (s1 - s0)


def draw_shared():
    """Market draws shared by all scenarios in one run (paired comparison)."""
    b = A["baseline"]
    return {
        "aov": tri(*b["aov_aed"]),
        "freq": tri(*b["orders_per_customer_month"]),
        "adopt_m12": tri(*b["agent_adoption_month12"]),
        "id_loss": tri(*b["repeat_loss_without_identity"]),
        "u_disc": random.random(),
        "u_incident": random.random(),
        "u_cost": random.random(),
    }


def tri_u(lohi, u):
    lo, mode, hi = lohi
    c = (mode - lo) / (hi - lo)
    return lo + math.sqrt(u * (hi - lo) * (mode - lo)) if u < c else hi - math.sqrt((1 - u) * (hi - lo) * (hi - mode))


def run_once(name, d):
    b = A["baseline"]
    s = A["scenarios"][name]
    sec = A["security"][name]
    customers, gm = b["active_digital_customers"], b["gross_margin"]
    aov, freq = d["aov"], d["freq"]
    disc = tri_u(s["extra_discount_agent"], d["u_disc"]) if isinstance(s["extra_discount_agent"], list) else s["extra_discount_agent"]

    year = {1: 0.0, 2: 0.0}
    identity_orders = total_agent_orders = media_lost = fraud_total = 0.0

    for m in range(1, 25):
        y = 1 if m <= 12 else 2
        if m <= 12:
            share = adoption_curve(m, b["agent_adoption_month1"], d["adopt_m12"])
        else:  # keeps growing in year 2, slower
            share = d["adopt_m12"] * (1 + b["year2_adoption_growth"] * (m - 12) / 12)
        agent_shoppers = customers * share
        direct_shoppers = customers - agent_shoppers

        d_orders = direct_shoppers * freq
        d_rev = d_orders * aov * (1 + b["attach_rate_direct"] * b["attach_value_ratio"])
        margin = d_rev * gm + d_orders * b["visits_per_order"] * b["retail_media_aed_per_visit"]
        fraud = d_rev * b["fraud_rate_direct"]

        a_freq = freq
        if y == 2:  # shoppers you cannot recognise get no personalisation or points, so they repeat less
            a_freq = freq * (1 - d["id_loss"] * (1 - s["identity_capture"]))
        a_orders = agent_shoppers * a_freq * s["volume_retained"] * (1 + s["convenience_uplift"])
        a_rev = a_orders * aov * (1 + s["attach_rate_agent"] * b["attach_value_ratio"]) * (1 - disc)
        margin += a_rev * gm
        margin += a_orders * b["visits_per_order"] * b["retail_media_aed_per_visit"] * s["media_retained"]
        media_lost += agent_shoppers * freq * b["visits_per_order"] * b["retail_media_aed_per_visit"] * (1 - s["media_retained"])
        fraud += a_rev * s["fraud_rate_agent"]
        identity_orders += a_orders * s["identity_capture"]
        total_agent_orders += a_orders
        margin -= s["run_cost_aed_month"] + fraud
        fraud_total += fraud
        year[y] += margin

    year[1] -= s["setup_cost_aed"]
    incident = d["u_incident"] < sec["p_major_incident_year"]
    incident_cost = tri_u(sec["incident_cost_aed"], d["u_cost"]) if incident else 0.0
    year[1] -= incident_cost

    return {"y1": year[1], "y2": year[2], "fraud": fraud_total, "incident": incident,
            "incident_cost": incident_cost,
            "identity_capture": identity_orders / total_agent_orders if total_agent_orders else 0,
            "media_lost": media_lost, "agent_orders": total_agent_orders}


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(p / 100 * len(xs)))]


def simulate_commerce():
    names = list(A["scenarios"])
    runs = {n: [] for n in names}
    for _ in range(RUNS):
        d = draw_shared()
        for n in names:
            runs[n].append(run_once(n, d))
    out = {}
    for n in names:
        r = runs[n]
        dy1 = [x["y1"] - b["y1"] for x, b in zip(r, runs["block"])]
        dy2 = [x["y2"] - b["y2"] for x, b in zip(r, runs["block"])]
        out[n] = {
            "label": A["scenarios"][n]["label"],
            "delta_y1_p10": pct(dy1, 10), "delta_y1_p50": pct(dy1, 50), "delta_y1_p90": pct(dy1, 90),
            "delta_y2_p10": pct(dy2, 10), "delta_y2_p50": pct(dy2, 50), "delta_y2_p90": pct(dy2, 90),
            "fraud_24m_p50": statistics.median(x["fraud"] for x in r),
            "incident_rate_y1": sum(x["incident"] for x in r) / RUNS,
            "expected_incident_cost": statistics.mean(x["incident_cost"] for x in r),
            "identity_capture": statistics.median(x["identity_capture"] for x in r),
            "media_lost_24m_p50": statistics.median(x["media_lost"] for x in r),
            "agent_orders_24m_p50": statistics.median(x["agent_orders"] for x in r),
        }
    return out


def simulate_work_agent():
    """Internal work agent (Claude Duet-style) for a head-office team. Hours, not sales."""
    w = A["work_agent"]
    res = []
    for _ in range(RUNS):
        saved = 0.0
        for _ in range(w["staff"]):
            gross = tri(*w["hours_saved_week"])
            review = tri(*w["review_hours_week"])
            rework = gross * tri(*w["rework_share"])
            saved += max(0.0, gross - review - rework)
        res.append(saved)
    weekly = statistics.median(res)
    cost_month = w["staff"] * w["seat_cost_aed_month"]
    value_month = weekly * 4.33 * w["loaded_cost_aed_hour"]
    return {
        "staff": w["staff"],
        "net_hours_week_p10": pct(res, 10),
        "net_hours_week_p50": weekly,
        "net_hours_week_p90": pct(res, 90),
        "fte_equivalent_p50": weekly / 40,
        "seat_cost_aed_month": cost_month,
        "time_value_aed_month_p50": value_month,
    }


if __name__ == "__main__":
    results = {"commerce": simulate_commerce(), "work_agent": simulate_work_agent(),
               "note": "Synthetic data. Fictional company. Assumptions in sim/assumptions.json."}
    (ROOT / "output").mkdir(exist_ok=True)
    (ROOT / "output" / "results.json").write_text(json.dumps(results, indent=2))
    f = lambda x: f"{x/1e6:+,.1f}M"
    print("Margin vs blocking agents (AED, paired runs). P10 / P50 / P90")
    print(f"{'scenario':<42}{'Year 1':>28}{'Year 2':>28}{'ID kept':>9}{'incident':>9}")
    for k, v in results["commerce"].items():
        y1 = f"{f(v['delta_y1_p10'])}/{f(v['delta_y1_p50'])}/{f(v['delta_y1_p90'])}"
        y2 = f"{f(v['delta_y2_p10'])}/{f(v['delta_y2_p50'])}/{f(v['delta_y2_p90'])}"
        print(f"{v['label']:<42}{y1:>28}{y2:>28}{v['identity_capture']:>9.0%}{v['incident_rate_y1']:>9.0%}")
        print(f"{'':<42}fraud 24m {v['fraud_24m_p50']/1e6:.1f}M  media lost 24m {v['media_lost_24m_p50']/1e6:.1f}M  agent orders {v['agent_orders_24m_p50']/1e3:,.0f}k")
    w = results["work_agent"]
    print(f"\nWork agent: {w['staff']} staff, net {w['net_hours_week_p50']:.0f} h/week saved "
          f"(P10 {w['net_hours_week_p10']:.0f}, P90 {w['net_hours_week_p90']:.0f}) = {w['fte_equivalent_p50']:.1f} FTE")
