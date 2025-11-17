# OpenFOAM on Windows Setup Guide

This guide walks you through setting up OpenFOAM on Windows using WSL2 (Windows Subsystem for Linux), along with gmsh for mesh generation.

## Prerequisites

- Windows 10 version 2004 or higher (Build 19041+) or Windows 11
- Administrator access on your Windows machine

## Step 1: Install WSL2

### Enable WSL
Open PowerShell as Administrator and run:

```powershell
wsl --install
```

This will:
- Enable WSL
- Install Ubuntu (default distribution)
- Set WSL2 as default

**Restart your computer** after this step.

### Alternative: Manual Installation
If the above doesn't work, run these commands in PowerShell (Admin):

```powershell
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
```

Restart, then:
```powershell
wsl --set-default-version 2
```

Install Ubuntu from Microsoft Store, then launch it and create a user account.

## Step 2: Install OpenFOAM in WSL

Open your WSL terminal (Ubuntu) and run:

### Option A: OpenFOAM.org version (v11)

```bash
# Add OpenFOAM repository
sudo sh -c "wget -O - https://dl.openfoam.org/gpg.key > /etc/apt/trusted.gpg.d/openfoam.asc"
sudo add-apt-repository http://dl.openfoam.org/ubuntu
sudo apt-get update

# Install OpenFOAM
sudo apt-get install openfoam11

# Add to your .bashrc for automatic sourcing
echo "source /opt/openfoam11/etc/bashrc" >> ~/.bashrc
source ~/.bashrc
```

### Option B: OpenFOAM.com version (v2312)

```bash
# Add repository
curl https://dl.openfoam.com/add-debian-repo.sh | sudo bash

# Install
sudo apt-get install openfoam2312-default

# Source it
echo "source /usr/lib/openfoam/openfoam2312/etc/bashrc" >> ~/.bashrc
source ~/.bashrc
```

### Verify Installation

```bash
# Check OpenFOAM version
openfoam -help

# Or check specific commands
simpleFoam -help
```

## Step 3: Install gmsh

Since you prefer using the gmsh API over the GUI, we'll install both the command-line tool and the Python API.

### Install gmsh binary

```bash
sudo apt-get update
sudo apt-get install gmsh
```

### Install Python and gmsh Python API

```bash
# Install Python 3 and pip
sudo apt-get install python3 python3-pip python3-venv

# Create a virtual environment (recommended)
python3 -m venv ~/openfoam-env
source ~/openfoam-env/bin/activate

# Install gmsh Python API
pip install --upgrade gmsh

# Also install other useful packages
pip install numpy matplotlib
```

### Verify gmsh Installation

```bash
# Check gmsh version
gmsh --version

# Test Python API
python3 -c "import gmsh; print(f'gmsh Python API version: {gmsh.__version__}')"
```

## Step 4: Set Up Your Workspace

```bash
# Create a workspace directory
mkdir -p ~/openfoam-projects
cd ~/openfoam-projects

# The workspace is accessible from Windows at:
# \\wsl$\Ubuntu\home\<username>\openfoam-projects
```

## Step 5: Access Files from Windows

Your WSL filesystem is accessible from Windows:
- Path: `\\wsl$\Ubuntu\home\<your-username>\`
- You can use VSCode, ParaView, or any Windows editor to work with files

## Step 6: Install ParaView (Optional, for visualization)

### Option A: ParaView in WSL with X11
```bash
# Install X11 server on Windows (VcXsrv or WSLg if on Windows 11)
sudo apt-get install paraview

# Run with X11 forwarding
paraview
```

### Option B: ParaView on Windows
Download and install ParaView for Windows from https://www.paraview.org/download/
- Open case files directly from `\\wsl$\Ubuntu\...`

## Step 7: Test Your Setup

Create a simple test case:

```bash
# Copy a tutorial
mkdir -p ~/openfoam-projects/test
cd ~/openfoam-projects/test
cp -r $FOAM_TUTORIALS/incompressible/simpleFoam/pitzDaily .
cd pitzDaily

# Run the case
./Allrun

# View results
paraview
```

## Using gmsh API with OpenFOAM

Here's a basic workflow:

1. Create mesh using gmsh Python API
2. Convert to OpenFOAM format using `gmshToFoam`
3. Run OpenFOAM simulation
4. Post-process results

Example script structure:
```python
import gmsh

# Initialize gmsh
gmsh.initialize()

# Create your geometry and mesh
# ... (your gmsh code)

# Export mesh
gmsh.write("mesh.msh")
gmsh.finalize()
```

Then convert:
```bash
gmshToFoam mesh.msh
```

## Tips for WSL Development

1. **Use VSCode with WSL extension**: Install "Remote - WSL" extension in VSCode to edit files directly in WSL

2. **Performance**: Keep your working files in the WSL filesystem (not /mnt/c/), it's much faster

3. **Activate environment**: Add to your ~/.bashrc:
   ```bash
   source /opt/openfoam11/etc/bashrc  # or your OpenFOAM version
   source ~/openfoam-env/bin/activate  # Python environment
   ```

4. **Memory**: WSL2 can be memory-hungry. Create `%UserProfile%\.wslconfig` on Windows:
   ```
   [wsl2]
   memory=8GB
   processors=4
   ```

## Common Issues

### "command not found" for OpenFOAM commands
- Make sure you sourced the bashrc: `source /opt/openfoam11/etc/bashrc`

### gmsh GUI not working
- This is expected in WSL without X11 server
- Use the API instead (which you prefer anyway!)
- Or install X11 server (VcXsrv) on Windows

### Slow file access
- Keep files in WSL filesystem (~/) not Windows (/mnt/c/)

## Next Steps

1. Check out OpenFOAM tutorials: `$FOAM_TUTORIALS`
2. Create your first mesh with gmsh API
3. Run a simple case to verify everything works

For examples and helper scripts, see the `examples/` directory in this repository.
