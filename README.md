# OpenFOAM on Windows Setup

A complete guide and example repository for setting up and using OpenFOAM on Windows with gmsh for mesh generation.

## Overview

This repository provides:
- Step-by-step setup instructions for OpenFOAM on Windows using WSL2
- gmsh Python API examples for mesh generation
- Helper scripts for common workflows
- Ready-to-use example cases

## Why This Setup?

- **OpenFOAM on Windows**: Uses WSL2 for near-native Linux performance
- **gmsh API**: Programmatic mesh generation (no GUI required)
- **Python-based**: Flexible, scriptable workflow
- **Beginner-friendly**: Clear documentation and examples

## Quick Start

### 1. Install OpenFOAM and gmsh

Follow the detailed instructions in [SETUP.md](SETUP.md)

**TL;DR:**
```bash
# On Windows PowerShell (Admin)
wsl --install

# In WSL Ubuntu terminal
sudo sh -c "wget -O - https://dl.openfoam.org/gpg.key > /etc/apt/trusted.gpg.d/openfoam.asc"
sudo add-apt-repository http://dl.openfoam.org/ubuntu
sudo apt-get update
sudo apt-get install openfoam11 gmsh python3 python3-pip

# Install Python packages
pip install -r requirements.txt

# Source OpenFOAM
echo "source /opt/openfoam11/etc/bashrc" >> ~/.bashrc
source ~/.bashrc
```

### 2. Run an Example

```bash
cd examples
./run_workflow.sh simple_pipe_mesh.py my_pipe_case
```

### 3. Explore the Examples

See [examples/README.md](examples/README.md) for detailed information on available examples.

## Repository Structure

```
.
├── README.md              # This file
├── SETUP.md              # Detailed setup instructions
├── requirements.txt      # Python dependencies
└── examples/
    ├── README.md         # Examples documentation
    ├── simple_pipe_mesh.py      # 3D pipe mesh generator
    ├── cavity_2d_mesh.py        # 2D cavity mesh generator
    └── run_workflow.sh          # Automated workflow script
```

## What You Can Do

- **Mesh Generation**: Create meshes programmatically using Python
- **CFD Simulations**: Run OpenFOAM solvers for fluid dynamics
- **Automation**: Script entire workflows from mesh to results
- **Version Control**: Track geometry and mesh parameters in git

## Typical Workflow

1. **Create mesh** using gmsh Python API
   ```bash
   python3 simple_pipe_mesh.py
   ```

2. **Convert to OpenFOAM**
   ```bash
   gmshToFoam pipe.msh
   ```

3. **Set up case** (boundary conditions, solver settings)
   ```bash
   # Edit 0/, system/, constant/ directories
   ```

4. **Run simulation**
   ```bash
   simpleFoam  # or icoFoam, pimpleFoam, etc.
   ```

5. **Visualize results**
   ```bash
   paraview
   ```

## Key Technologies

- **OpenFOAM**: Open-source CFD toolbox
- **gmsh**: 3D finite element mesh generator
- **WSL2**: Windows Subsystem for Linux
- **Python**: Scripting and automation

## Use Cases

This setup is ideal for:
- Learning CFD and OpenFOAM
- Automating mesh generation
- Parametric studies (vary geometry, run simulations)
- Research and development
- Educational projects

## Requirements

- Windows 10 (version 2004+) or Windows 11
- ~20 GB free disk space
- 8 GB RAM minimum (16 GB recommended)
- Administrator access

## Getting Help

- Read [SETUP.md](SETUP.md) for installation issues
- Check [examples/README.md](examples/README.md) for usage examples
- See [OpenFOAM Documentation](https://www.openfoam.com/documentation)
- See [gmsh Documentation](https://gmsh.info/doc/texinfo/gmsh.html)

## Tips for Windows Users

1. **File Access**: Your WSL files are at `\\wsl$\Ubuntu\home\<username>\`
2. **Performance**: Keep files in WSL filesystem (~/) not Windows (/mnt/c/)
3. **VSCode**: Install "Remote - WSL" extension for seamless editing
4. **Memory**: Configure WSL2 memory in `%UserProfile%\.wslconfig`

## Common Commands Reference

```bash
# OpenFOAM
checkMesh              # Verify mesh quality
simpleFoam            # Steady-state solver
icoFoam               # Transient incompressible solver
paraFoam              # Launch ParaView
foamCloneCase         # Clone a case structure

# gmsh
gmsh file.geo -3      # Generate 3D mesh from .geo file
gmshToFoam file.msh   # Convert gmsh mesh to OpenFOAM

# Mesh conversion
gmshToFoam mesh.msh                    # gmsh to OpenFOAM
foamMeshToFluent                       # OpenFOAM to Fluent
```

## Next Steps

1. Complete the setup: [SETUP.md](SETUP.md)
2. Try the examples: [examples/](examples/)
3. Learn OpenFOAM basics: [OpenFOAM User Guide](https://www.openfoam.com/documentation/user-guide)
4. Explore gmsh API: [gmsh tutorials](https://gitlab.onelab.info/gmsh/gmsh/-/tree/master/tutorials/python)

## Contributing

Feel free to add your own examples, improve documentation, or report issues!

## License

This repository is for educational purposes. OpenFOAM and gmsh are subject to their respective licenses.

---

**Happy meshing and simulating!** 🌊
