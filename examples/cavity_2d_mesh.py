#!/usr/bin/env python3
"""
2D lid-driven cavity mesh generator using gmsh Python API.
Creates a structured 2D mesh for the classic CFD benchmark case.

Usage:
    python3 cavity_2d_mesh.py [--size MESH_SIZE] [--nx CELLS_X] [--ny CELLS_Y]

Output:
    cavity.msh - Gmsh mesh file

Then convert to OpenFOAM:
    gmshToFoam cavity.msh
    # For 2D cases, you may need to run:
    # extrudeMesh
"""

import gmsh
import sys
import argparse

def create_cavity_mesh(cavity_size=0.1, mesh_size=0.005, nx=20, ny=20):
    """
    Create a 2D structured mesh for lid-driven cavity.

    Args:
        cavity_size: Side length of the square cavity (m)
        mesh_size: Target mesh element size (m)
        nx: Number of cells in x direction
        ny: Number of cells in y direction
    """

    # Initialize gmsh
    gmsh.initialize()
    gmsh.model.add("cavity")

    # Create points (corners of the square)
    print("Creating cavity geometry...")
    p1 = gmsh.model.geo.addPoint(0, 0, 0, mesh_size)
    p2 = gmsh.model.geo.addPoint(cavity_size, 0, 0, mesh_size)
    p3 = gmsh.model.geo.addPoint(cavity_size, cavity_size, 0, mesh_size)
    p4 = gmsh.model.geo.addPoint(0, cavity_size, 0, mesh_size)

    # Create lines
    l1 = gmsh.model.geo.addLine(p1, p2)  # Bottom
    l2 = gmsh.model.geo.addLine(p2, p3)  # Right
    l3 = gmsh.model.geo.addLine(p3, p4)  # Top (moving lid)
    l4 = gmsh.model.geo.addLine(p4, p1)  # Left

    # Create curve loop and surface
    curve_loop = gmsh.model.geo.addCurveLoop([l1, l2, l3, l4])
    surface = gmsh.model.geo.addPlaneSurface([curve_loop])

    # Synchronize
    gmsh.model.geo.synchronize()

    # Set transfinite mesh (structured)
    print("Setting up structured mesh...")
    gmsh.model.mesh.setTransfiniteCurve(l1, nx + 1)  # Bottom
    gmsh.model.mesh.setTransfiniteCurve(l3, nx + 1)  # Top
    gmsh.model.mesh.setTransfiniteCurve(l2, ny + 1)  # Right
    gmsh.model.mesh.setTransfiniteCurve(l4, ny + 1)  # Left

    # Make the surface structured too
    gmsh.model.mesh.setTransfiniteSurface(surface)
    gmsh.model.mesh.setRecombine(2, surface)  # Use quads instead of triangles

    # Define physical groups for boundaries
    print("Defining physical boundaries...")
    gmsh.model.addPhysicalGroup(1, [l1], name="fixedWalls_bottom")
    gmsh.model.addPhysicalGroup(1, [l2], name="fixedWalls_right")
    gmsh.model.addPhysicalGroup(1, [l3], name="movingWall")
    gmsh.model.addPhysicalGroup(1, [l4], name="fixedWalls_left")

    # Define physical surface (the fluid domain)
    gmsh.model.addPhysicalGroup(2, [surface], name="domain")

    # Generate 2D mesh
    print("Generating mesh...")
    gmsh.model.mesh.generate(2)

    # Get mesh statistics
    node_count = len(gmsh.model.mesh.getNodes()[0])
    element_count = len(gmsh.model.mesh.getElements(2, surface)[1])

    print(f"\nMesh statistics:")
    print(f"  Cavity size: {cavity_size} m")
    print(f"  Grid: {nx} x {ny} cells")
    print(f"  Nodes: {node_count}")
    print(f"  Elements: {element_count}")

    # Save mesh
    output_file = "cavity.msh"
    gmsh.write(output_file)
    print(f"\nMesh saved to: {output_file}")

    # Finalize
    gmsh.finalize()

    print("\n" + "="*60)
    print("Next steps for OpenFOAM 2D case:")
    print("="*60)
    print("1. Convert mesh:")
    print("   gmshToFoam cavity.msh")
    print("\n2. For a proper 2D case, create one cell thickness:")
    print("   # Edit constant/polyMesh/boundary (set empty type for frontAndBack)")
    print("   # Or check if gmshToFoam created the proper 2D structure")
    print("\n3. Check mesh:")
    print("   checkMesh")
    print("\n4. Set up your case:")
    print("   - 0/ directory: initial conditions (U, p)")
    print("   - system/: controlDict, fvSchemes, fvSolution")
    print("   - constant/: physicalProperties")
    print("\n5. Run simulation:")
    print("   icoFoam  # or simpleFoam for steady-state")

def main():
    parser = argparse.ArgumentParser(
        description='Generate 2D lid-driven cavity mesh for OpenFOAM'
    )
    parser.add_argument('--size', type=float, default=0.1,
                        help='Cavity side length in meters (default: 0.1)')
    parser.add_argument('--mesh-size', type=float, default=0.005,
                        help='Target mesh element size (default: 0.005)')
    parser.add_argument('--nx', type=int, default=20,
                        help='Number of cells in x direction (default: 20)')
    parser.add_argument('--ny', type=int, default=20,
                        help='Number of cells in y direction (default: 20)')

    args = parser.parse_args()

    try:
        create_cavity_mesh(
            cavity_size=args.size,
            mesh_size=args.mesh_size,
            nx=args.nx,
            ny=args.ny
        )
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        gmsh.finalize()
        sys.exit(1)

if __name__ == "__main__":
    main()
