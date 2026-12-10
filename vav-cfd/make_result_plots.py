import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt


def parse_xd(value):
    return float(str(value).replace("D", ""))


# ------------------------------------------------------------
# Load data
# ------------------------------------------------------------

wake = pd.read_csv("wake_summary.csv")
sensor = pd.read_csv("sensor_summary.csv")

wake["xD"] = wake["x_over_D"].map(parse_xd)
sensor["xD"] = sensor["x_over_D"].map(parse_xd)


# ------------------------------------------------------------
# 1. Wake recovery
# ------------------------------------------------------------

fig, ax = plt.subplots(figsize=(7.2, 4.6))

for angle in (0, 30, 60):
    d = wake[wake["damper_angle_deg"] == angle]

    ax.plot(
        d["xD"],
        d["CoV_Ux"],
        marker="o",
        linewidth=1.8,
        label=rf"${angle}^\circ$"
    )

ax.set_xlabel(r"Downstream distance, $x/D$")
ax.set_ylabel(r"Coefficient of variation, $\sigma_{U_x}/\bar{U}_x$")
ax.set_title("Downstream Recovery of Axial-Velocity Uniformity")

ax.set_xticks([0.5, 1, 2, 3, 4, 5])
ax.grid(alpha=0.25)
ax.legend(title="Damper angle")

fig.tight_layout()

fig.savefig("wake_recovery.pdf", bbox_inches="tight")
fig.savefig("wake_recovery.png", dpi=300, bbox_inches="tight")

plt.close(fig)

print("wrote wake_recovery")


# ------------------------------------------------------------
# 2. Centerline virtual sensor error
# ------------------------------------------------------------

fig, ax = plt.subplots(figsize=(7.2, 4.6))

for angle in (0, 30, 60):
    d = sensor[sensor["damper_angle_deg"] == angle]

    ax.plot(
        d["xD"],
        d["flow_estimate_error_pct"],
        marker="o",
        linewidth=1.8,
        label=rf"${angle}^\circ$"
    )

ax.set_xlabel(r"Downstream distance, $x/D$")
ax.set_ylabel("Absolute flow-estimate error (%)")
ax.set_title("Virtual Centerline Sensor Error")

ax.set_xticks([0.5, 1, 2, 3, 4, 5])
ax.grid(alpha=0.25)
ax.legend(title="Damper angle")

fig.tight_layout()

fig.savefig("sensor_error.pdf", bbox_inches="tight")
fig.savefig("sensor_error.png", dpi=300, bbox_inches="tight")

plt.close(fig)

print("wrote sensor_error")
