import matplotlib.pyplot as plt
import matplotlib.image as mpimg


cases = [
    ("velocity_slice_00deg.png", r"(a) $0^\circ$"),
    ("velocity_slice_30deg.png", r"(b) $30^\circ$"),
    ("velocity_slice_60deg.png", r"(c) $60^\circ$"),
]

fig, axes = plt.subplots(
    3,
    1,
    figsize=(12, 7),
)

for ax, (filename, label) in zip(axes, cases):
    image = mpimg.imread(filename)

    ax.imshow(image)
    ax.axis("off")

    ax.text(
        0.015,
        0.92,
        label,
        transform=ax.transAxes,
        fontsize=12,
        fontweight="bold",
    )

fig.tight_layout(pad=0.2)

fig.savefig(
    "velocity_slices_comparison.png",
    dpi=300,
    bbox_inches="tight",
)

print("Created velocity_slices_comparison.png")

