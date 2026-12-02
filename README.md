## Research motivation

I became interested in singlet fission while learning about Professor Dr. Brian Rolczynski’s research at the University of Nevada, Reno. In the group’s paper, Topological Control of Singlet Fission(https://doi.org/10.1063/5.0339622), one result stood out to me. Their calculations predicted enhanced singlet-fission efficiency for the Kagome lattice and linked that result, in part, to how its sites are connected. That made me curious about how those connections change when a network extends from two dimensions into three. 

That question motivated me to learn Python and build this 3D lattice generator. I started with two structures from the paper, Kagome and Lieb, and built three-dimensional analogues so I could rotate each model and see which sites are nearest neighbors. This project is my first step toward studying how three-dimensional molecular arrangements might influence singlet fission.

## [Open the interactive 3D viewer] https://triptykanizfatema.github.io/3d-lattice-models/
## Example outputs

| 3D Kagome | 3D Lieb |
| --- | --- |
| ![3D Kagome model with corner-sharing tetrahedra](outputs/kagome.png) | ![3D Lieb model with sites at the corners and edge centers of a cubic lattice](outputs/lieb.png) |
| 3 × 3 × 3 primitive cells · 108 sites · 252 connections | 2 × 2 × 2 cubic cells · 32 sites · 36 connections |
| [Site coordinates](outputs/kagome_sites.csv) · [Nearest-neighbor pairs](outputs/kagome_edges.csv) | [Site coordinates](outputs/lieb_sites.csv) · [Nearest-neighbor pairs](outputs/lieb_edges.csv) |

Each point is a lattice site. Each line joins a pair of nearest neighbors within the finite cluster. Both examples use `a = 2` in model units. The nearest-neighbor distance is 2 units in the Kagome model and 1 unit in the Lieb model, where `a` specifies the full cubic cell side.

The first five site coordinates from each generator are shown below, rounded to three decimal places where needed. The CSV files above contain all sites and use the same zero-based site IDs as the connection lists.

| Site ID | 3D Kagome (x, y, z) | 3D Lieb (x, y, z) |
| ---: | --- | --- |
| 0 | (0, 0, 0) | (0, 0, 0) |
| 1 | (2, 0, 0) | (1, 0, 0) |
| 2 | (1, 1.732, 0) | (0, 1, 0) |
| 3 | (1, 0.577, 1.633) | (0, 0, 1) |
| 4 | (4, 0, 0) | (2, 0, 0) |

# 3D lattice models

Interactive geometric models of a 3D Kagome analogue built from corner-sharing tetrahedra and a three-dimensional Lieb lattice. Each Python generator builds Cartesian coordinates and a list of nearest-neighbor bonds for a finite cluster with open boundaries.

Open `index.html` in a browser to rotate either model, zoom, and inspect site coordinates.

| Model | Example size | Sites | Bonds | Meaning of a |
| --- | --- | ---: | ---: | --- |
| 3D Kagome | 3 × 3 × 3 primitive cells | 108 | 252 | Nearest-neighbor distance |
| 3D Lieb | 2 × 2 × 2 cubic cells | 32 | 36 | Cubic cell side length |

A 3D Kagome bulk site has six neighbors. On the Lieb lattice, bulk corner sites have six neighbors and bulk edge centers have two. Both examples omit bonds that would cross the cluster boundary. All coordinates are in model units.

## Running locally

Use a Python 3 environment, then install the dependencies.

```shell
python -m pip install -r requirements.txt
```

- Run `python kagome.py` or `python lieb.py` to open a Matplotlib figure.
- Run `python build_viewer.py` to regenerate the standalone `index.html` with Plotly.
- To explore another size in the web figure, set `nx`, `ny`, `nz`, and `a` in the generator calls in `build_viewer.py`. Use positive integers for the cell counts and a positive length. Regenerate the HTML afterward.
