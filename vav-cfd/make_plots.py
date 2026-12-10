import pandas as pd
import matplotlib.pyplot as plt


def xd_to_float(s):
    return float(str(s).replace("D", ""))


wake = pd.read_csv("wake_summary.csv")
sensor = pd.read_csv("sensor_summary.csv")

wake["xD"] = wake["x_over_D"].map(xd_to_float)
sensor["xD"] = sensor["x_over_D"].map(xd_to_float)


# ------------------------------------------------------------
# Figure 2: velocity-profile nonuniformity
# ------------------------------------------------------------

fig, ax = plt.subplots(figsize=(7.2, 4.6))

for angle in (0, 30, 60):
    d = wake[wake["damper_angle_deg"] == angle]

    ax.plot(
        d["xD"],
        d["CoV_Ux"],
        marker="o",
        label=rf"${angle}^\circ$",
    )

ax.set_xlabel(r"Downstream distance, $x/D$")
ax.set_ylabel(r"Coefficient of variation, $\sigma_{U_x}/\bar{U}_x$")
ax.set_title("Downstream Recovery of Axial-Velocity Uniformity")

ax.grid(alpha=0.25)
ax.legend(title="Damper angle")

fig.tight_layout()

fig.savefig("wake_recovery.pdf", bbox_inches="tight")
fig.savefig("wake_recovery.png", dpi=300, bbox_inches="tight")


# ------------------------------------------------------------
# Figure 3: virtual centerline sensor error
# ------------------------------------------------------------

fig, ax = plt.subplots(figsize=(7.2, 4.6))

for angle in (0, 30, 60):
    d = sensor[sensor["damper_angle_deg"] == angle]

    ax.plot(
        d["xD"],
        d["flow_estimate_error_pct"],
        marker="o",
        label=rf"${angle}^\circ$",
    )

ax.set_xlabel(r"Downstream distance, $x/D$")
ax.set_ylabel("Absolute flow-estimate error (%)")
ax.set_title("Error of a Virtual Centerline Velocity Sensor")

ax.grid(alpha=0.25)
ax.legend(title="Damper angle")

fig.tight_layout()

fig.savefig("sensor_error.pdf", bbox_inches="tight")
fig.savefig("sensor_error.png", dpi=300, bbox_inches="tight")

print("Created:")
print("  wake_recovery.pdf")
print("  wake_recovery.png")
print("  sensor_error.pdf")
print("  sensor_error.png")
