from pathlib import Path

from paraview.simple import (
    OpenFOAMReader,
    Slice,
    CreateView,
    Show,
    Hide,
    ColorBy,
    GetColorTransferFunction,
    GetOpacityTransferFunction,
    GetScalarBar,
    SaveScreenshot,
    Render,
    ResetSession,
    _DisableFirstRenderCameraReset,
)

# ---------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------

PROJECT = Path.cwd()

ANGLES = ("00", "30", "60")

IMAGE_WIDTH = 2400
IMAGE_HEIGHT = 700

# Common physical velocity range for EVERY figure
U_MIN = 0.0
U_MAX = 45.0

# Slice through the centre of the circular duct.
#
# Duct axis: X
# Damper rotation axis: Y
# Therefore y = 0 gives the longitudinal X-Z centre plane.
SLICE_ORIGIN = [1.0, 0.0, 0.0]
SLICE_NORMAL = [0.0, 1.0, 0.0]

# Identical orthographic camera for every case.
#
# Looking along -Y toward the X-Z slice.
CAMERA_POSITION = [1.0, -3.0, 0.0]
CAMERA_FOCAL_POINT = [1.0, 0.0, 0.0]
CAMERA_VIEW_UP = [0.0, 0.0, 1.0]

# Controls zoom in parallel projection.
# ~0.32 gives enough margin around the full 2 m duct
# with a 2400 x 700 render.
CAMERA_PARALLEL_SCALE = 0.32

# Background
BACKGROUND = [0.33, 0.32, 0.31]


# ---------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------

for angle in ANGLES:

    print()
    print("=" * 60)
    print(f"Rendering {angle} degree case")
    print("=" * 60)

    # Absolutely clean ParaView state between cases.
    ResetSession()

    # Critical for reproducible camera framing:
    # Show() must not silently refit the first dataset.
    _DisableFirstRenderCameraReset()

    case_dir = PROJECT / "cases" / f"vav_{angle}"
    foam_file = case_dir / f"vav_{angle}.foam"

    # paraFoam normally makes this tiny marker file.
    # Create it automatically if it does not exist.
    foam_file.touch(exist_ok=True)

    if not case_dir.exists():
        raise RuntimeError(f"Case directory not found: {case_dir}")

    # -----------------------------------------------------------------
    # OpenFOAM reader
    # -----------------------------------------------------------------

    reader = OpenFOAMReader(
        registrationName=f"VAV_{angle}",
        FileName=str(foam_file),
    )

    reader.MeshRegions = ["internalMesh"]
    reader.CellArrays = ["U"]

    # Discover available timesteps.
    reader.UpdatePipelineInformation()

    if not reader.TimestepValues:
        raise RuntimeError(
            f"No timesteps found for {angle} degree case"
        )

    latest_time = max(reader.TimestepValues)

    print("Available timesteps:", list(reader.TimestepValues))
    print("Using timestep:", latest_time)

    reader.UpdatePipeline(time=latest_time)

    # -----------------------------------------------------------------
    # View
    # -----------------------------------------------------------------

    view = CreateView("RenderView")

    view.ViewSize = [IMAGE_WIDTH, IMAGE_HEIGHT]
    view.ViewTime = latest_time

    view.Background = BACKGROUND

    # Clean figure: no little XYZ triad.
    view.OrientationAxesVisibility = 0

    # -----------------------------------------------------------------
    # Longitudinal centre slice
    # -----------------------------------------------------------------

    sl = Slice(
        registrationName=f"centreSlice_{angle}",
        Input=reader,
    )

    sl.SliceType = "Plane"

    sl.SliceType.Origin = SLICE_ORIGIN
    sl.SliceType.Normal = SLICE_NORMAL

    sl.UpdatePipeline(time=latest_time)

    display = Show(sl, view)
    Hide(reader, view)

    # -----------------------------------------------------------------
    # Velocity magnitude colouring
    # -----------------------------------------------------------------

    ColorBy(
        display,
        ("CELLS", "U", "Magnitude"),
    )

    lut = GetColorTransferFunction("U")
    lut.RescaleTransferFunction(U_MIN, U_MAX)

    opacity = GetOpacityTransferFunction("U")
    opacity.RescaleTransferFunction(U_MIN, U_MAX)

    # -----------------------------------------------------------------
    # FIXED camera
    # -----------------------------------------------------------------

    view.CameraParallelProjection = 1

    view.CameraPosition = CAMERA_POSITION
    view.CameraFocalPoint = CAMERA_FOCAL_POINT
    view.CameraViewUp = CAMERA_VIEW_UP

    view.CameraParallelScale = CAMERA_PARALLEL_SCALE
    view.CenterOfRotation = CAMERA_FOCAL_POINT

    # -----------------------------------------------------------------
    # Common colour legend
    # -----------------------------------------------------------------

    display.SetScalarBarVisibility(view, True)

    scalar_bar = GetScalarBar(lut, view)

    scalar_bar.Title = "|U|"
    scalar_bar.ComponentTitle = "m/s"

    scalar_bar.WindowLocation = "Upper Right Corner"

    # Keep the legend compact.
    scalar_bar.ScalarBarLength = 0.30

    # -----------------------------------------------------------------
    # Render + save
    # -----------------------------------------------------------------

    Render(view)

    output = PROJECT / f"velocity_slice_{angle}deg.png"

    SaveScreenshot(
        str(output),
        view,
        ImageResolution=[IMAGE_WIDTH, IMAGE_HEIGHT],
    )

    print("Saved:", output)


print()
print("Done.")
