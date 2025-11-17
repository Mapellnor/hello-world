#!/bin/bash
#
# OpenFOAM + gmsh Workflow Helper Script
#
# This script helps automate common workflows for OpenFOAM cases
# with gmsh-generated meshes.
#
# Usage:
#   ./run_workflow.sh <mesh_script> [case_directory]
#
# Example:
#   ./run_workflow.sh simple_pipe_mesh.py my_pipe_case
#

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
print_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_step() {
    echo ""
    echo "========================================"
    echo "$1"
    echo "========================================"
}

# Check arguments
if [ $# -lt 1 ]; then
    echo "Usage: $0 <mesh_script> [case_directory]"
    echo ""
    echo "Examples:"
    echo "  $0 simple_pipe_mesh.py"
    echo "  $0 cavity_2d_mesh.py my_cavity_case"
    exit 1
fi

MESH_SCRIPT=$1
CASE_DIR=${2:-openfoam_case}

# Check if OpenFOAM is sourced
if [ -z "$WM_PROJECT" ]; then
    print_error "OpenFOAM environment not loaded!"
    echo "Please source OpenFOAM bashrc:"
    echo "  source /opt/openfoam11/etc/bashrc"
    echo "Or add it to your ~/.bashrc"
    exit 1
fi

print_info "Using OpenFOAM: $WM_PROJECT_DIR"

# Check if mesh script exists
if [ ! -f "$MESH_SCRIPT" ]; then
    print_error "Mesh script not found: $MESH_SCRIPT"
    exit 1
fi

# Step 1: Generate mesh with gmsh
print_step "Step 1: Generating mesh with gmsh"
python3 "$MESH_SCRIPT"

if [ ! -f "*.msh" ]; then
    print_error "No .msh file generated!"
    exit 1
fi

# Find the generated mesh file
MSH_FILE=$(ls -t *.msh | head -1)
print_info "Found mesh file: $MSH_FILE"

# Step 2: Create OpenFOAM case directory structure
print_step "Step 2: Setting up OpenFOAM case directory"

if [ -d "$CASE_DIR" ]; then
    print_warn "Case directory $CASE_DIR already exists!"
    read -p "Overwrite? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf "$CASE_DIR"
    else
        print_info "Aborting."
        exit 0
    fi
fi

mkdir -p "$CASE_DIR"
cd "$CASE_DIR"

# Create directory structure
mkdir -p constant/polyMesh
mkdir -p system
mkdir -p 0

print_info "Created case directory structure"

# Step 3: Convert mesh to OpenFOAM format
print_step "Step 3: Converting mesh to OpenFOAM format"
gmshToFoam ../"$MSH_FILE"

# Step 4: Check mesh
print_step "Step 4: Checking mesh quality"
checkMesh | tee checkMesh.log

# Check if mesh is OK
if grep -q "Failed" checkMesh.log; then
    print_error "Mesh check failed! See checkMesh.log for details"
    exit 1
else
    print_info "Mesh check passed!"
fi

# Step 5: Display boundary patches
print_step "Step 5: Boundary patches"
print_info "Available patches:"
cat constant/polyMesh/boundary

# Summary
print_step "Setup Complete!"
echo "Case directory: $CASE_DIR"
echo ""
echo "Next steps:"
echo "  1. Set up initial conditions in 0/ directory"
echo "  2. Configure system/controlDict"
echo "  3. Configure system/fvSchemes"
echo "  4. Configure system/fvSolution"
echo "  5. Set up constant/physicalProperties or constant/transportProperties"
echo "  6. Run your solver (e.g., simpleFoam, icoFoam, etc.)"
echo ""
echo "Useful commands:"
echo "  paraFoam           # Visualize the mesh/results"
echo "  checkMesh          # Verify mesh quality"
echo "  foamListTimes      # List available time directories"
echo "  foamLog log        # Extract data from log files"

cd ..
