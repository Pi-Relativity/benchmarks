"""
Pi Relativity: 3D Isometric Cube Projection & Hexagonal-Simplicial Geometry Visualizer
Visualizes the 2:sqrt(3) aspect ratio, circumcircle remainder epsilon_0 = 2*pi - 6,
concentric shell tiers H_k, and 3D regular-tetrahedral (N = 4) buckling.
Author: James E. McClure (Independent Researcher, London, UK)

Requirements: numpy, matplotlib
Run: python hex_perspective_3d.py
"""

import numpy as np
import matplotlib.pyplot as plt

EPSILON_0 = 2.0 * np.pi - 6.0


def generate_hex_perspective_figure():
    fig = plt.figure(figsize=(15, 4.8), dpi=150)
    fig.patch.set_facecolor("#0B111E")

    # --------------------------------------------------------------------------
    # Panel A: 2:sqrt(3) Isometric Cube Hexagon & Outer Circle of Light (2*pi*R)
    # --------------------------------------------------------------------------
    ax1 = fig.add_subplot(1, 3, 1)
    ax1.set_facecolor("#111927")
    ax1.tick_params(colors="#CBD5E1", labelsize=8.5)
    for spine in ax1.spines.values():
        spine.set_color("#334155")

    # Outer Circle of Light (Circumcircle R = 1, perimeter = 2*pi)
    theta_c = np.linspace(0, 2 * np.pi, 400)
    ax1.plot(np.cos(theta_c), np.sin(theta_c), color="#F8FAFC", lw=2.2, label="Circle of Light ($2\\pi R$)")

    # Inscribed Regular Hexagon (pointy-top: height = 2R, width = sqrt(3)R, chords = 6R)
    angles_hex = np.deg2rad(np.arange(30, 420, 60))
    hx, hy = np.cos(angles_hex), np.sin(angles_hex)
    ax1.plot(hx, hy, color="#FBBF24", lw=2.0, label="Hexagonal Chords ($6R$)")

    # Isometric Cube Y-Spokes meeting at 120 degrees
    for ang in np.deg2rad([30, 150, 270]):
        ax1.plot([0, np.cos(ang)], [0, np.sin(ang)], color="#F59E0B", lw=1.4, ls="--")

    # Highlight the 6 outer vertices where the Circle of Light kisses the lattice
    ax1.scatter(hx[:-1], hy[:-1], color="#38BDF8", s=55, zorder=5, label="6 Simplicial Vertices")
    ax1.set_xlim(-1.25, 1.25)
    ax1.set_ylim(-1.25, 1.25)
    ax1.set_aspect("equal")
    ax1.set_title("2 : $\\sqrt{3}$ Isometric Cube & $\\epsilon_0$ Gap", color="#F8FAFC", fontsize=10.5, fontweight="bold")
    ax1.legend(loc="lower left", fontsize=7.8, facecolor="#0B111E", edgecolor="#334155", labelcolor="#F8FAFC")

    # --------------------------------------------------------------------------
    # Panel B: Concentric Centered-Hexagonal Shell Tiers (H_1 to H_4)
    # --------------------------------------------------------------------------
    ax2 = fig.add_subplot(1, 3, 2)
    ax2.set_facecolor("#111927")
    ax2.tick_params(colors="#CBD5E1", labelsize=8.5)
    for spine in ax2.spines.values():
        spine.set_color("#334155")

    tier_colors = ["#F8FAFC", "#FBBF24", "#38BDF8", "#34D399"]
    tier_labels = ["k=1 (1 node)", "k=2 (7 nodes)", "k=3 (19 nodes)", "k=4 (37 nodes)"]

    # Axial coordinate scan for centered hexagonal tiers k = 1..4
    k_max = 4
    for tier in range(1, k_max + 1):
        r_ring = tier - 1
        pts_x, pts_y = [], []
        for q in range(-r_ring, r_ring + 1):
            for r in range(-r_ring, r_ring + 1):
                s = -q - r
                if max(abs(q), abs(r), abs(s)) == r_ring:
                    x = np.sqrt(3.0) * (q + 0.5 * r)
                    y = 1.5 * r
                    pts_x.append(x)
                    pts_y.append(y)
        ax2.scatter(pts_x, pts_y, color=tier_colors[tier - 1], s=48, label=tier_labels[tier - 1], zorder=4)

    ax2.set_xlim(-6.2, 6.2)
    ax2.set_ylim(-6.2, 6.2)
    ax2.set_aspect("equal")
    ax2.set_title("Radial Shell Tiers $H_k = 3k(k-1)+1$", color="#F8FAFC", fontsize=10.5, fontweight="bold")
    ax2.legend(loc="lower right", fontsize=7.8, facecolor="#0B111E", edgecolor="#334155", labelcolor="#F8FAFC")

    # --------------------------------------------------------------------------
    # Panel C: 3D Regular Tetrahedron (N = 4 Simplicial Closure)
    # --------------------------------------------------------------------------
    ax3 = fig.add_subplot(1, 3, 3, projection="3d")
    ax3.set_facecolor("#111927")
    ax3.xaxis.pane.fill = False
    ax3.yaxis.pane.fill = False
    ax3.zaxis.pane.fill = False
    ax3.tick_params(colors="#94A3B8", labelsize=7.5)

    # Regular tetrahedron vertices inscribed in unit cube
    verts = np.array([
        [1.0,  1.0,  1.0],
        [1.0, -1.0, -1.0],
        [-1.0, 1.0, -1.0],
        [-1.0, -1.0, 1.0]
    ]) / np.sqrt(3.0)

    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    for i, j in edges:
        ax3.plot(
            [verts[i, 0], verts[j, 0]],
            [verts[i, 1], verts[j, 1]],
            [verts[i, 2], verts[j, 2]],
            color="#FBBF24",
            lw=2.2
        )

    ax3.scatter(verts[:, 0], verts[:, 1], verts[:, 2], color="#38BDF8", s=75, zorder=5)
    ax3.set_xlim(-0.85, 0.85)
    ax3.set_ylim(-0.85, 0.85)
    ax3.set_zlim(-0.85, 0.85)
    ax3.set_title("3D Tetrahedral Closure ($N = 4$)", color="#F8FAFC", fontsize=10.5, fontweight="bold")

    plt.tight_layout()
    plt.savefig("hex_perspective_3d.png", facecolor=fig.get_facecolor())
    print("Saved 3D hexagonal & simplicial geometry figure to: hex_perspective_3d.png")


if __name__ == "__main__":
    generate_hex_perspective_figure()
