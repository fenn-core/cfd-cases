import csv
import re
from pathlib import Path

U_bulk = 4.0
rho = 1.188  # kg/m^3, approx air at 24 C and 1 atm

angles = ("00", "30", "60")

raw = []

for angle in angles:
    path = Path(f"cases/vav_{angle}/results/pressureLoss.log")

    if not path.exists():
        raise RuntimeError(f"Missing {path}")

    text = path.read_text()

    inlet = re.search(
        r"areaAverage\(inlet\) of p = ([+\-0-9.eE]+)",
        text
    )

    outlet = re.search(
        r"areaAverage\(outlet\) of p = ([+\-0-9.eE]+)",
        text
    )

    if not inlet or not outlet:
        raise RuntimeError(
            f"Could not parse inlet/outlet pressure for {angle} deg"
        )

    p_in = float(inlet.group(1))
    p_out = float(outlet.group(1))

    # OpenFOAM incompressible p is kinematic pressure [m^2/s^2]
    dp_kin = p_in - p_out

    # Convert to Pa
    dp_pa = rho * dp_kin

    # Loss coefficient
    K = dp_kin / (0.5 * U_bulk**2)

    raw.append({
        "angle": int(angle),
        "p_in": p_in,
        "p_out": p_out,
        "dp_kin": dp_kin,
        "dp_pa": dp_pa,
        "K": K,
    })

baseline = raw[0]

rows = []

for r in raw:
    excess_dp_kin = r["dp_kin"] - baseline["dp_kin"]
    excess_dp_pa = rho * excess_dp_kin
    excess_K = r["K"] - baseline["K"]

    rows.append([
        r["angle"],
        r["p_in"],
        r["p_out"],
        r["dp_kin"],
        r["dp_pa"],
        r["K"],
        excess_dp_pa,
        excess_K,
    ])

with open("pressure_summary.csv", "w", newline="") as f:
    w = csv.writer(f)

    w.writerow([
        "damper_angle_deg",
        "p_in_kinematic",
        "p_out_kinematic",
        "domain_dp_kinematic",
        "domain_dp_Pa",
        "domain_K",
        "excess_dp_vs_0deg_Pa",
        "excess_K_vs_0deg",
    ])

    w.writerows(rows)

print("wrote pressure_summary.csv")
