import gmsh
import os

gmsh.initialize()
gmsh.model.add("vav_60")

gmsh.model.occ.importShapes("cad/vav_60.step")
gmsh.model.occ.synchronize()

# ----- Physical boundaries -----

inlet = gmsh.model.addPhysicalGroup(2, [3])
gmsh.model.setPhysicalName(2, inlet, "inlet")

outlet = gmsh.model.addPhysicalGroup(2, [2])
gmsh.model.setPhysicalName(2, outlet, "outlet")

wall = gmsh.model.addPhysicalGroup(2, [1])
gmsh.model.setPhysicalName(2, wall, "wall")

damper = gmsh.model.addPhysicalGroup(2, [4, 5, 6])
gmsh.model.setPhysicalName(2, damper, "damper")

fluid = gmsh.model.addPhysicalGroup(3, [1])
gmsh.model.setPhysicalName(3, fluid, "fluid")

# ----- Local refinement around damper -----

distance = gmsh.model.mesh.field.add("Distance")
gmsh.model.mesh.field.setNumbers(
    distance, "SurfacesList", [4, 5, 6]
)

threshold = gmsh.model.mesh.field.add("Threshold")
gmsh.model.mesh.field.setNumber(threshold, "InField", distance)

# All dimensions here are still mm
gmsh.model.mesh.field.setNumber(threshold, "SizeMin", 2.0)
gmsh.model.mesh.field.setNumber(threshold, "SizeMax", 12.0)
gmsh.model.mesh.field.setNumber(threshold, "DistMin", 5.0)
gmsh.model.mesh.field.setNumber(threshold, "DistMax", 100.0)

# ----- Wake refinement -----

wake = gmsh.model.mesh.field.add("Box")

gmsh.model.mesh.field.setNumber(wake, "VIn", 6.0)
gmsh.model.mesh.field.setNumber(wake, "VOut", 12.0)

gmsh.model.mesh.field.setNumber(wake, "XMin", 800.0)
gmsh.model.mesh.field.setNumber(wake, "XMax", 1800.0)

gmsh.model.mesh.field.setNumber(wake, "YMin", -100.0)
gmsh.model.mesh.field.setNumber(wake, "YMax", 100.0)

gmsh.model.mesh.field.setNumber(wake, "ZMin", -100.0)
gmsh.model.mesh.field.setNumber(wake, "ZMax", 100.0)

# Use whichever field requests the smaller cell
combined = gmsh.model.mesh.field.add("Min")
gmsh.model.mesh.field.setNumbers(
    combined,
    "FieldsList",
    [threshold, wake]
)

gmsh.model.mesh.field.setAsBackgroundMesh(combined)

# ----- Generate tetrahedral volume mesh -----

gmsh.model.mesh.generate(3)

# Write coordinates in metres instead of CAD millimetres
gmsh.option.setNumber("Mesh.ScalingFactor", 0.001)

# Conservative format for gmshToFoam
gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)
gmsh.option.setNumber("Mesh.Binary", 0)

os.makedirs("mesh", exist_ok=True)
gmsh.write("mesh/vav_60.msh")

gmsh.finalize()
