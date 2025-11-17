# OpenFOAM + gmsh Examples

This directory contains example scripts and workflows for generating meshes with gmsh Python API and using them with OpenFOAM.

## Available Examples

### 1. Simple Pipe Mesh (`simple_pipe_mesh.py`)

Generates a 3D cylindrical pipe mesh with defined inlet, outlet, and wall boundaries.

**Usage:**
```bash
python3 simple_pipe_mesh.py
```

**Output:**
- `pipe.msh` - Mesh file in gmsh format

**Convert to OpenFOAM:**
```bash
gmshToFoam pipe.msh
checkMesh
```

**Use case:** Flow through pipes, channel flow simulations

### 2. 2D Cavity Mesh (`cavity_2d_mesh.py`)

Generates a structured 2D mesh for the classic lid-driven cavity benchmark case.

**Usage:**
```bash
# Default 20x20 grid
python3 cavity_2d_mesh.py

# Custom resolution
python3 cavity_2d_mesh.py --nx 50 --ny 50

# Custom size
python3 cavity_2d_mesh.py --size 0.2 --nx 40 --ny 40
```

**Output:**
- `cavity.msh` - Mesh file in gmsh format

**Use case:** Lid-driven cavity, 2D flow validation

### 3. Workflow Helper Script (`run_workflow.sh`)

Automates the complete workflow from mesh generation to OpenFOAM case setup.

**Usage:**
```bash
# Basic usage
./run_workflow.sh simple_pipe_mesh.py

# Specify custom case directory
./run_workflow.sh cavity_2d_mesh.py my_cavity_simulation
```

**What it does:**
1. Runs the Python mesh generation script
2. Creates OpenFOAM case directory structure
3. Converts mesh using `gmshToFoam`
4. Runs `checkMesh` to verify quality
5. Displays boundary patches

## Quick Start

### 1. Make sure you have the environment set up

See the main [SETUP.md](../SETUP.md) for installation instructions.

### 2. Activate your Python environment

```bash
source ~/openfoam-env/bin/activate
```

### 3. Run an example

```bash
# Using the workflow script (recommended)
./run_workflow.sh simple_pipe_mesh.py my_first_case

# Or manually
python3 simple_pipe_mesh.py
mkdir -p test_case/constant
gmshToFoam pipe.msh
checkMesh -case test_case
```

## Creating Your Own Mesh Scripts

Here's a basic template:

```python
#!/usr/bin/env python3
import gmsh

# Initialize
gmsh.initialize()
gmsh.model.add("my_model")

# 1. Create geometry
# ... use gmsh.model.geo or gmsh.model.occ

# 2. Synchronize
gmsh.model.occ.synchronize()

# 3. Define physical groups (these become OpenFOAM patches)
gmsh.model.addPhysicalGroup(2, [surface_tag], name="inlet")
gmsh.model.addPhysicalGroup(2, [surface_tag], name="outlet")
gmsh.model.addPhysicalGroup(3, [volume_tag], name="internal")

# 4. Generate mesh
gmsh.model.mesh.generate(3)  # 2 for 2D, 3 for 3D

# 5. Save
gmsh.write("my_mesh.msh")
gmsh.finalize()
```

## Common Patterns

### Structured Mesh (Quads/Hexes)

```python
# For curves
gmsh.model.mesh.setTransfiniteCurve(curve_tag, num_nodes)

# For surfaces (2D)
gmsh.model.mesh.setTransfiniteSurface(surface_tag)
gmsh.model.mesh.setRecombine(2, surface_tag)

# For volumes (3D)
gmsh.model.mesh.setTransfiniteVolume(volume_tag)
gmsh.model.mesh.setRecombine(3, volume_tag)
```

### Refined Regions

```python
# Set different mesh sizes at points
gmsh.model.mesh.setSize([(0, point_tag)], size)

# Or use mesh size fields
field_tag = gmsh.model.mesh.field.add("Box")
gmsh.model.mesh.field.setNumber(field_tag, "VIn", fine_size)
gmsh.model.mesh.field.setNumber(field_tag, "VOut", coarse_size)
gmsh.model.mesh.field.setAsBackgroundMesh(field_tag)
```

### Import CAD Geometry

```python
# Import STEP/IGES file
gmsh.model.occ.importShapes("geometry.step")
gmsh.model.occ.synchronize()

# Then mesh as usual
```

## Tips

1. **Name your physical groups carefully** - They become patch names in OpenFOAM
2. **Always create a volume/surface physical group** - OpenFOAM needs the domain defined
3. **Check boundary orientation** - Use `checkMesh` to verify
4. **Start simple** - Test with coarse meshes first
5. **Use mesh optimization** - `gmsh.model.mesh.optimize()` improves quality

## Troubleshooting

### gmshToFoam errors

- **"No physical groups found"**: Make sure you defined physical groups in your Python script
- **"Negative volume cells"**: Check surface orientations in gmsh

### Poor mesh quality

- Try `gmsh.model.mesh.optimize("Netgen")`
- Reduce mesh size transition rates
- Use structured meshes where possible

### 2D cases not working

- OpenFOAM needs a "empty" boundary condition for the front and back
- Or use `extrudeMesh` to create a thin 3D mesh
- Check that you have one cell thickness

## Resources

- [gmsh Python API documentation](https://gmsh.info/doc/texinfo/gmsh.html#Gmsh-API)
- [OpenFOAM User Guide](https://www.openfoam.com/documentation/user-guide)
- [gmsh tutorials](https://gitlab.onelab.info/gmsh/gmsh/-/tree/master/tutorials/python)

## Next Steps

1. Run the examples to familiarize yourself with the workflow
2. Modify the example scripts for your geometry
3. Learn about OpenFOAM boundary conditions and solvers
4. Set up a complete case with initial conditions and solver settings
