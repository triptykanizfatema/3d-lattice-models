"""Pyrochlore lattice generator and Matplotlib preview."""

import numpy as np
import matplotlib.pyplot as plt

def kagome3d_lattice(nx=3, ny=3, nz=3, a=2.0):
    """
    Generates a finite pyrochlore lattice with nearest-neighbor distance a.
    Just as 2D Kagomé is made of corner-sharing triangles,
    the pyrochlore lattice is made of corner-sharing tetrahedra.

    It is based on a Face-Centered Cubic (FCC) lattice with a 4-site basis:
    - A: The origin of the unit cell
    - B, C, D: The other three corners of the tetrahedron
    """
    positions = []
    index_map = {}
    idx = 0

    # Half of each primitive FCC translation vector
    v1 = a * np.array([1.0, 0.0, 0.0])
    v2 = a * np.array([0.5, 3**(0.5)/2, 0.0])
    v3 = a * np.array([0.5, 1/(2*(3**(0.5))), (2/3)**0.5])

    # 1. THE LOOPS: Sweep through 3D space
    for iz in range(nz):
        for iy in range(ny):
            for ix in range(nx):
                # Calculate the origin of this specific FCC unit cell
                origin = 2*((ix * v1) + (iy * v2) + (iz * v3))

                # Site A: Origin of the tetrahedron
                positions.append(origin)
                index_map[(ix, iy, iz, "A")] = idx
                idx += 1

                # Site B: Shifted along v1
                positions.append(origin + v1)
                index_map[(ix, iy, iz, "B")] = idx
                idx += 1

                # Site C: Shifted along v2
                positions.append(origin + v2 )
                index_map[(ix, iy, iz, "C")] = idx
                idx += 1

                # Site D: Shifted along v3
                positions.append(origin + v3 )
                index_map[(ix, iy, iz, "D")] = idx
                idx += 1

    positions = np.array(positions)
    edges = []

    # 2. THE TOPOLOGY (Wiring it up)
    for iz in range(nz):
        for iy in range(ny):
            for ix in range(nx):
                # Grab the ID numbers for the 4 atoms in the current tetrahedron
                A = index_map[(ix, iy, iz, "A")]
                B = index_map[(ix, iy, iz, "B")]
                C = index_map[(ix, iy, iz, "C")]
                D = index_map[(ix, iy, iz, "D")]

                # Intra-cell connections (The 6 edges of the local tetrahedron)
                edges.append((A, B))
                edges.append((A, C))
                edges.append((A, D))
                edges.append((B, C))
                edges.append((B, D))
                edges.append((C, D))

                # Inter-cell connections (Corner-sharing with neighboring tetrahedra)
                # Bulk sites have six neighbors. Open boundaries truncate some bonds.
                if ix + 1 < nx:
                    edges.append((B, index_map[(ix + 1, iy, iz, "A")]))
                if iy + 1 < ny:
                    edges.append((C, index_map[(ix, iy + 1, iz, "A")]))
                if iz + 1 < nz:
                    edges.append((D, index_map[(ix, iy, iz + 1, "A")]))

                if ix + 1 < nx and iy - 1 >= 0:
                    edges.append((B, index_map[(ix + 1, iy - 1, iz, "C")]))
                if ix + 1 < nx and iz - 1 >= 0:
                    edges.append((B, index_map[(ix + 1, iy, iz - 1, "D")]))
                if iy + 1 < ny and iz - 1 >= 0:
                    edges.append((C, index_map[(ix, iy + 1, iz - 1, "D")]))

    return positions, edges

# 3. VISUALIZATION (Plotting the 3D output)
if __name__ == '__main__':
    # Generate a 3x3x3 grid of the 3D Kagome (Pyrochlore) Lattice
    pos, edges = kagome3d_lattice(nx=3, ny=3, nz=3, a=2.0)

    # Setup 3D plot
    fig = plt.figure(figsize=(10, 10))
    ax = fig.add_subplot(111, projection='3d')

    # Draw the connections (Topology)
    for (i, j) in edges:
        ax.plot([pos[i, 0], pos[j, 0]],
                [pos[i, 1], pos[j, 1]],
                [pos[i, 2], pos[j, 2]], 'k-', alpha=0.4, linewidth=1.5)

    # Draw the atoms (Coordinates)
    ax.scatter(pos[:, 0], pos[:, 1], pos[:, 2],
               c='darkorange', s=80, edgecolors='black', depthshade=True)

    ax.set_title("Pyrochlore Lattice\nCorner-Sharing Tetrahedra", fontsize=14, fontweight='bold')
    ax.set_xlabel('X (model units)')
    ax.set_ylabel('Y (model units)')
    ax.set_zlabel('Z (model units)')

    # Make the viewing angle optimal for seeing the tetrahedra
    ax.view_init(elev=20, azim=45)

    plt.tight_layout()
    ax.set_box_aspect(np.ptp(pos, axis=0))
    plt.show()
