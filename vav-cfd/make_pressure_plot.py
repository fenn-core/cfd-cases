import matplotlib

# Headless/non-interactive backend.
# Must be set BEFORE importing pyplot.
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt

print("Reading CSV...")
df = pd.read_csv("pressure_summary.csv")

print("Creating figure...")
fig, ax = plt.subplots(figsize=(6.5, 4.5))

ax.bar(
    df["damper_angle_deg"].astype(str),
    df["domain_dp_Pa"]
)

ax.set_xlabel("Damper angle (deg)")
ax.set_ylabel(r"Domain pressure drop, $\Delta p$ (Pa)")
ax.set_title("Pressure-Loss Penalty with Damper Closure")

ax.grid(axis="y", alpha=0.25)

fig.tight_layout()

print("Writing PDF...")
fig.savefig("pressure_loss.pdf", bbox_inches="tight")

print("Writing PNG...")
fig.savefig("pressure_loss.png", dpi=300, bbox_inches="tight")

plt.close(fig)

print("Done.")
