import gmsh
import os
import sys

angle = int(sys.argv[1])
stem = f"{angle:02d}"

cad = f"cad/vav_{stem}.step"
out = f"mesh/vav_{stem}.msh"

gmsh.initialize()
gmsh.model.add(f"vav_{stem}")

gmsh.model.occ.importShapes(cad)
gmsh.model.occ.synchronize()

surfaces = [tag for dim, tag in gmsh.model.getEntities(2)]

def bbox(tag):
    return gmsh.model.getBoundingBox(2, tag)

def area(tag):
    return gmsh.model.occ.getMass(2, tag)

def com(tag):
    return gmsh.model.occ.getCenterOfMass(2, tag)

# End caps have essentially zero extent in x
end_caps = [
    tag for tag in surfaces
    if abs(bbox(tag)[3] - bbox(tag)[0]) < 1e-6
]

if len(end_caps) != 2:
    raise RuntimeError(
        f"Expected 2 duct end caps, found {len(end_caps)}: {end_caps}"
    )

inlet = min(end_caps, key=lambda t: com(t)[0])
outlet = max(end_caps, key=lambda t: com(t)[0])

remaining = [t for t in surfaces if t not in (inlet, outlet)]

# Outer cylindrical duct wall is overwhelmingly the largest remaining surface
wall = max(remaining, key=area)

# Everything else is the blade cavity
damper = [t for t in remaining if t != wall]

print(f"{stem} deg")
print(f"  inlet  = {inlet}")
print(f"  outlet = {outlet}")
print(f"  wall   = {wall}")
print(f"  damper = {damper}")

pg = gmsh.model.addPhysicalGroup(2, [inlet])
gmsh.model.setPhysicalName(2, pg, "inlet")

pg = gmsh.model.addPhysicalGroup(2, [outlet])
gmsh.model.setPhysicalName(2, pg, "outlet")

pg = gmsh.model.addPhysicalGroup(2, [wall])
gmsh.model.setPhysicalName(2, pg, "wall")

pg = gmsh.model.addPhysicalGroup(2, damper)
gmsh.model.setPhysicalName(2, pg, "damper")

volumes = [tag for dim, tag in gmsh.model.getEntities(3)]

if len(volumes) != 1:
    raise RuntimeError(f"Expected one fluid volume, found {volumes}")

pg = gmsh.model.addPhysicalGroup(3, volumes)
gmsh.model.setPhysicalName(3, pg, "fluid")

# Fine mesh close to blade
distance = gmsh.model.mesh.field.add("Distance")
gmsh.model.mesh.field.setNumbers(distance, "SurfacesList", damper)

threshold = gmsh.model.mesh.field.add("Threshold")
gmsh.model.mesh.field.setNumber(threshold, "InField", distance)
gmsh.model.mesh.field.setNumber(threshold, "SizeMin", 2.0)
gmsh.model.mesh.field.setNumber(threshold, "SizeMax", 12.0)
gmsh.model.mesh.field.setNumber(threshold, "DistMin", 5.0)
gmsh.model.mesh.field.setNumber(threshold, "DistMax", 100.0)

# Refined downstream wake
wake = gmsh.model.mesh.field.add("Box")
gmsh.model.mesh.field.setNumber(wake, "VIn", 6.0)
gmsh.model.mesh.field.setNumber(wake, "VOut", 12.0)

gmsh.model.mesh.field.setNumber(wake, "XMin", 800.0)
gmsh.model.mesh.field.setNumber(wake, "XMax", 1800.0)

gmsh.model.mesh.field.setNumber(wake, "YMin", -100.0)
gmsh.model.mesh.field.setNumber(wake, "YMax", 100.0)

gmsh.model.mesh.field.setNumber(wake, "ZMin", -100.0)
gmsh.model.mesh.field.setNumber(wake, "ZMax", 100.0)

combined = gmsh.model.mesh.field.add("Min")
gmsh.model.mesh.field.setNumbers(
    combined, "FieldsList", [threshold, wake]
)
gmsh.model.mesh.field.setAsBackgroundMesh(combined)

gmsh.model.mesh.generate(3)

# CAD is mm, OpenFOAM case is m
gmsh.option.setNumber("Mesh.ScalingFactor", 0.001)
gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)
gmsh.option.setNumber("Mesh.Binary", 0)

os.makedirs("mesh", exist_ok=True)
gmsh.write(out)

gmsh.finalize()
