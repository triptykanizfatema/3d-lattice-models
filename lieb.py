"""Three-dimensional Lieb lattice generator and Matplotlib preview."""

import numpy as np
import matplotlib.pyplot as plt

def lieb3d_lattice(nx=2, ny=2, nz=2, a=2.0):
    """
    Generates a finite edge-centered cubic Lieb lattice with cubic spacing a.
    A 3D Lieb unit cell has 4 sites:
    - A: The corner site (origin of the cell)
    - B: The center of the X-axis edge
    - C: The center of the Y-axis edge
    - D: The center of the Z-axis edge
    """
    positions = []
    index_map = {}
    idx = 0

    # 1. THE LOOPS: Sweep through 3D space (Z, then Y, then X)
    for iz in range(nz):
        for iy in range(ny):
            for ix in range(nx):
                # Calculate the starting corner (origin) of this specific unit cell
                origin = np.array([ix * a, iy * a, iz * a])

                # Site A: Corner
                positions.append(origin)
                index_map[(ix, iy, iz, "A")] = idx
                idx += 1

                # Site B: Center of the X-edge (move half a step in X)
                positions.append(origin + np.array([a / 2, 0.0, 0.0]))
                index_map[(ix, iy, iz, "B")] = idx
                idx += 1

                # Site C: Center of the Y-edge (move half a step in Y)
                positions.append(origin + np.array([0.0, a / 2, 0.0]))
                index_map[(ix, iy, iz, "C")] = idx
                idx += 1

                # Site D: Center of the Z-edge (move half a step in Z)
                positions.append(origin + np.array([0.0, 0.0, a / 2]))
                index_map[(ix, iy, iz, "D")] = idx
                idx += 1

    positions = np.array(positions)
    edges = []

    # 2. THE TOPOLOGY (Wiring it up)
    for iz in range(nz):
        for iy in range(ny):
            for ix in range(nx):
                # Grab the ID numbers for the 4 atoms in the current cell
                A = index_map[(ix, iy, iz, "A")]
                B = index_map[(ix, iy, iz, "B")]
                C = index_map[(ix, iy, iz, "C")]
                D = index_map[(ix, iy, iz, "D")]

                # Connect the corner (A) to its own edge centers (B, C, D)
                edges.append((A, B))
                edges.append((A, C))
                edges.append((A, D))

                # Connect the edge centers to the corners of the NEXT adjacent cells
                if ix + 1 < nx:
                    edges.append((B, index_map[(ix + 1, iy, iz, "A")]))
                if iy + 1 < ny:
                    edges.append((C, index_map[(ix, iy + 1, iz, "A")]))
                if iz + 1 < nz:
                    edges.append((D, index_map[(ix, iy, iz + 1, "A")]))

    return positions, edges

# 3. VISUALIZATION (So you can see it!)
if __name__ == '__main__':
    # Generate a small 2x2x2 grid of the 3D Lieb Lattice
    pos, edges = lieb3d_lattice(nx=2, ny=2, nz=2, a=2.0)

    # Setup 3D plot
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='3d')

    # Draw the connections (Topology)
    for (i, j) in edges:
        ax.plot([pos[i, 0], pos[j, 0]],
                [pos[i, 1], pos[j, 1]],
                [pos[i, 2], pos[j, 2]], 'k-', alpha=0.5)

    # Draw the atoms (Coordinates)
    ax.scatter(pos[:, 0], pos[:, 1], pos[:, 2], c='steelblue', s=100, edgecolors='black')

    ax.set_title("3D Lieb Lattice (Corners + Edge Centers)")
    ax.set_xlabel('X (model units)')
    ax.set_ylabel('Y (model units)')
    ax.set_zlabel('Z (model units)')
    ax.set_box_aspect(np.ptp(pos, axis=0))
    plt.show()
