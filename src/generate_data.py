import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

# ---------- پله ۶: کدهای خطا ----------
error_codes = pd.DataFrame([
    {"code": "E-101", "description": "Overspeed", "severity": "medium", "related_component": "motor"},
    {"code": "E-204", "description": "Bearing temperature high", "severity": "high", "related_component": "bearing"},
    {"code": "E-305", "description": "Brake pressure low", "severity": "high", "related_component": "brake"},
    {"code": "E-410", "description": "Door sensor fault", "severity": "low", "related_component": "door"},
    {"code": "E-502", "description": "Coupler vibration anomaly", "severity": "high", "related_component": "coupler"},
])

# ---------- پله ۷: قطعات ----------
component_types = ["bearing", "brake", "motor", "door", "coupler"]
components = []

for train_num in range(1, 11):
    train_id = f"TR-{train_num:02d}"
    for ctype in component_types:
        n_instances = 2 if ctype in ["motor", "coupler"] else 4
        for i in range(n_instances):
            components.append({
                "component_id": f"{ctype.upper()}_{train_id}_{i+1}",
                "component_type": ctype,
                "train_id": train_id,
                "install_date": datetime(2023, 1, 1) + timedelta(days=np.random.randint(0, 365)),
                "manufacturer": np.random.choice(["Siemens", "Bombardier", "Alstom", "GE"]),
                "expected_life_hours": int(np.random.normal(20000, 3000)),
                "train_model": np.random.choice(["X200", "X300", "X400"]),
                "position": f"P{i+1}",
            })

components_df = pd.DataFrame(components)
print("Components:", components_df.shape)

# ---------- پله ۸: شبیه‌سازی یک قطعه ----------
def simulate_component(component, start_date, n_days=1800):
    readings = []
    comp_type = component["component_type"]

    if comp_type == "bearing":
        base_temp, base_vib = 65, 2.5
    elif comp_type == "brake":
        base_temp, base_vib = 50, 1.8
    elif comp_type == "motor":
        base_temp, base_vib = 70, 3.0
    elif comp_type == "door":
        base_temp, base_vib = 40, 1.0
    else:
        base_temp, base_vib = 45, 2.0

    life_days = max(60, int(component["expected_life_hours"] / 24 * np.random.uniform(0.7, 1.2)))
    life_days = min(life_days, n_days)

    for day in range(life_days):
        progress = day / life_days

        if progress < 0.7:
            temp = base_temp + np.random.normal(0, 1.5)
            vib = base_vib + np.random.normal(0, 0.2)
            error = None
        elif progress < 0.9:
            factor = (progress - 0.7) / 0.2
            temp = base_temp + factor * 12 + np.random.normal(0, 2)
            vib = base_vib + factor * 2.5 + np.random.normal(0, 0.4)
            error = "E-204" if np.random.random() < 0.15 * factor else None
        else:
            factor = (progress - 0.9) / 0.1
            temp = base_temp + 12 + factor * 18 + np.random.normal(0, 3)
            vib = base_vib + 2.5 + factor * 4 + np.random.normal(0, 0.6)
            error = "E-204" if np.random.random() < 0.7 else None

        readings.append({
            "component_id": component["component_id"],
            "component_type": comp_type,
            "train_id": component["train_id"],
            "timestamp": start_date + timedelta(days=day),
            "temperature_c": round(temp, 2),
            "vibration_mm_s": round(vib, 2),
            "error_code": error,
            "days_to_failure": life_days - day,
        })

    return readings, start_date + timedelta(days=life_days)

# ---------- پله ۹: حلقه تولید همه خوانش‌ها ----------
all_readings = []
all_failures = []
failure_id = 0
start_date = datetime(2024, 1, 1)

for _, comp in components_df.iterrows():
    readings, failure_time = simulate_component(comp, start_date)
    all_readings.extend(readings)
    failure_id += 1
    all_failures.append({
        "failure_id": failure_id,
        "component_id": comp["component_id"],
        "failure_time": failure_time,
        "failure_type": np.random.choice(["wear", "crack", "overheating", "loose"]),
        "severity": np.random.choice(["minor", "major", "critical"], p=[0.3, 0.5, 0.2]),
        "downtime_hours": round(np.random.uniform(1, 48), 1),
        "repaired_at": failure_time + timedelta(hours=np.random.uniform(1, 48)),
    })

readings_df = pd.DataFrame(all_readings)
failures_df = pd.DataFrame(all_failures)
print("Readings:", readings_df.shape)
print("Failures:", failures_df.shape)

# ---------- پله ۱۰: ذخیره CSVها ----------
readings_df.to_csv("data/raw/sensor_readings.csv", index=False)
failures_df.to_csv("data/raw/failures.csv", index=False)
components_df.to_csv("data/raw/components.csv", index=False)
error_codes.to_csv("data/raw/error_codes.csv", index=False)
print("Saved all CSVs to data/raw/")