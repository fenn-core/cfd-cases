from pathlib import Path

stations = [
    ("0p5D", 0.9),
    ("1D",   1.0),
    ("2D",   1.2),
    ("3D",   1.4),
    ("4D",   1.6),
    ("5D",   1.8),
]

parts = []

for name, x in stations:
    for operation in ("areaAverage", "CoV"):
        fname = f"station_{name}_{operation}"

        parts.append(f"""
{fname}
{{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_{name};

    sampledSurfaceDict
    {{
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {{
            basePoint       ({x} 0 0);
            normalVector    (1 0 0);
        }}

        interpolate     true;
    }}

    operation       {operation};
    fields          (Ux);
}}
""")

points = "\n".join(
    f"        ({x} 0 0)" for _, x in stations
)

parts.append(f"""
centerlineProbes
{{
    type            probes;
    libs            (sampling);

    fields          (U);

    probeLocations
    (
{points}
    );
}}
""")

Path("planeFunctions.inc").write_text("\n".join(parts))
