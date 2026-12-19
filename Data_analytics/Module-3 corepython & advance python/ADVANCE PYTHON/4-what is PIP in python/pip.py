# PIP in Python

"""
PIP is the standard package and dependency manager for Python.

PIP stands for "Pip Installs Packages" (formerly "Pip Package Installer").
It allows developers to download, install, update, remove, and manage third-party
Python libraries from PyPI (Python Package Index) or other package indexes.

Key features:
- Installs packages:           pip install package_name
- Installs a specific version: pip install package_name==1.0.0
- Updates a package:           pip install --upgrade package_name
- Removes a package:           pip uninstall package_name
- Lists installed packages:    pip list
- Shows package details:       pip show package_name
- Checks dependencies:         pip check
- Creates a requirements file: pip freeze > requirements.txt
- Installs requirements:       pip install -r requirements.txt
- Searches package metadata:   pip index versions package_name

Python package example:
    pip install numpy

Then it can be imported in Python:
    import numpy as np

Virtual environments:
PIP should usually be used inside a virtual environment so that each project
has its own isolated set of packages and versions.

Create and activate a virtual environment:
    python -m venv myenv

Windows activation:
    myenv\\Scripts\\activate

Linux/macOS activation:
    source myenv/bin/activate

Check or update PIP:
    python -m pip --version
    python -m pip install --upgrade pip

Why use PIP:
- Saves time by avoiding manual library installation.
- Resolves and manages package dependencies.
- Supports PyPI and private package indexes.
- Helps create reproducible Python environments.
- Works through the command prompt or terminal.
"""

print("PIP is the package manager used to install and manage Python libraries.")

# Common PIP commands
print("Install a package:", "pip install package_name")
print("Install a specific version:", "pip install package_name==1.0.0")
print("Upgrade a package:", "pip install --upgrade package_name")
print("Uninstall a package:", "pip uninstall package_name")
print("List installed packages:", "pip list")
print("Show package information:", "pip show package_name")
print("Install from requirements.txt:", "pip install -r requirements.txt")
