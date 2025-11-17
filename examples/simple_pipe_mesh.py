#!/usr/bin/env python3
"""
Simple pipe mesh generator using gmsh Python API.
This creates a 3D cylindrical pipe mesh suitable for OpenFOAM simulations.

Usage:
    python3 simple_pipe_mesh.py

Output:
    pipe.msh - Gmsh mesh file

Then convert to OpenFOAM:
    gmshToFoam pipe.msh
"""

import gmsh
import sys

# Pipe geometry parameters (in meters)
PIPE_LENGTH = 2.0
PIPE_RADIUS = 0.05
MESH_SIZE = 0.01  # Characteristic mesh size

def create_pipe_mesh():
    """Create a simple 3D pipe mesh with inlet, outlet, and wall boundaries."""

    # Initialize gmsh
    gmsh.initialize()
    gmsh.model.add("pipe")

    # Create geometry
    print("Creating pipe geometry...")

    # Create a cylinder
    # Center at origin, axis along z, radius and length as specified
    cylinder = gmsh.model.occ.addCylinder(0, 0, 0, 0, 0, PIPE_LENGTH, PIPE_RADIUS)

    # Synchronize to apply the changes
    gmsh.model.occ.synchronize()

    # Set mesh size
    gmsh.option.setNumber("Mesh.CharacteristicLengthMin", MESH_SIZE)
    gmsh.option.setNumber("Mesh.CharacteristicLengthMax", MESH_SIZE)

    # Define physical groups for OpenFOAM boundaries
    print("Defining physical boundaries...")

    # Get all surfaces
    surfaces = gmsh.model.getEntities(2)

    # The cylinder has 3 surfaces:
    # - Two circular faces (inlet and outlet)
    # - One curved surface (wall)

    # Get surface tags
    surface_tags = [s[1] for s in surfaces]

    # Identify surfaces by their center of mass
    inlet_tag = None
    outlet_tag = None
    wall_tags = []

    for tag in surface_tags:
        com = gmsh.model.occ.getCenterOfMass(2, tag)
        # Inlet is at z ≈ 0
        if abs(com[2]) < 1e-6:
            inlet_tag = tag
        # Outlet is at z ≈ PIPE_LENGTH
        elif abs(com[2] - PIPE_LENGTH) < 1e-6:
            outlet_tag = tag
        # Everything else is wall
        else:
            wall_tags.append(tag)

    # Create physical groups (these become patches in OpenFOAM)
    gmsh.model.addPhysicalGroup(2, [inlet_tag], name="inlet")
    gmsh.model.addPhysicalGroup(2, [outlet_tag], name="outlet")
    gmsh.model.addPhysicalGroup(2, wall_tags, name="wall")

    # Create physical volume (the fluid domain)
    volumes = gmsh.model.getEntities(3)
    volume_tags = [v[1] for v in volumes]
    gmsh.model.addPhysicalGroup(3, volume_tags, name="internal")

    # Generate 3D mesh
    print("Generating mesh...")
    gmsh.model.mesh.generate(3)

    # Optimize mesh quality
    print("Optimizing mesh...")
    gmsh.model.mesh.optimize("Netgen")

    # Get mesh statistics
    node_count = len(gmsh.model.mesh.getNodes()[0])
    element_count = sum([len(gmsh.model.mesh.getElements(3, tag)[1])
                         for tag in volume_tags])

    print(f"Mesh statistics:")
    print(f"  Nodes: {node_count}")
    print(f"  Elements: {element_count}")

    # Save mesh
    output_file = "pipe.msh"
    gmsh.write(output_file)
    print(f"Mesh saved to: {output_file}")

    # Optional: Launch GUI to view mesh (only if X11 is available)
    # gmsh.fltk.run()

    # Finalize
    gmsh.finalize()

    print("\nNext steps:")
    print("1. Convert to OpenFOAM: gmshToFoam pipe.msh")
    print("2. Check the mesh: checkMesh")
    print("3. Set up your case in the 'constant' and 'system' directories")

if __name__ == "__main__":
    try:
        create_pipe_mesh()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        gmsh.finalize()
        sys.exit(1)
