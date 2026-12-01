"""
Pi Relativity: 3D Isometric vs. Perspective Hexagonal Depth Simulator
Visualizes:
  1. 2:sqrt(3) isometric cube projection & circumcircle remainder epsilon_0 = 2*pi - 6
  2. Orthographic concentric shell tiers H_k = 3k(k-1) + 1
  3. Radial perspective depth foreshortening (1/k apparent scale across shell tiers)
  4. 3D regular tetrahedral (N = 4) buckling
Author: James E. McClure (Independent Researcher, London, UK)

Requirements: numpy, matplotlib
Run: python hex_perspective_3d.py
"""

import numpy as np
import matplotlib.pyplot as plt

EPSILON_0 = 2.0 * np.pi - 6.0


def generate_hex_perspective_figure():
    fig = plt.figure(figsize=(16, 4.4), dpi=150)
    fig.patch.set_facecolor("#0B111E")

    # --------------------------------------------------------------------------
    # Panel 1: 2:sqrt(3) Isometric Cube Hexagon & Outer Circle of Light (2*pi*R)
    # --------------------------------------------------------------------------
    ax1 = fig.add_subplot(1, 4, 1)
    ax1.set_facecolor("#111927")
    ax1.tick_params(colors="#CBD5E1", labelsize=8)
    for spine in ax1.spines.values():
        spine.set_color("#334155")

    theta_c = np.linspace(0, 2 * np.pi, 400)
    ax1.plot(np.cos(theta_c), np.sin(theta_c), color="#F8FAFC", lw=2.0, label="Circle of Light (2*pi*R)")

    angles_hex = np.deg2rad(np.arange(30, 420, 60))
    hx, hy = np.cos(angles_hex), np.sin(angles_hex)
    ax1.plot(hx, hy, color="#FBBF24", lw=1.9, label="Hexagonal Chords (6R)")

    for ang in np.deg2rad([30, 150, 270]):
        ax1.plot([0, np.cos(ang)], [0, np.sin(ang)], color="#F59E0B", lw=1.3, ls="--")

    ax1.scatter(hx[:-1], hy[:-1], color="#38BDF8", s=45, zorder=5, label="6 Simplicial Vertices")
    ax1.set_xlim(-1.25, 1.25)
    ax1.set_ylim(-1.25, 1.25)
    ax1.set_aspect("equal")
    ax1.set_title("2 : sqrt(3) Isometric Cube", color="#F8FAFC", fontsize=9.8, fontweight="bold")
    ax1.legend(loc="lower left", fontsize=7.2, facecolor="#0B111E", edgecolor="#334155", labelcolor="#F8FAFC")

    # --------------------------------------------------------------------------
    # Panel 2: Orthographic Shell Tiers (Flat Lattice Spacing)
    # --------------------------------------------------------------------------
    ax2 = fig.add_subplot(1, 4, 2)
    ax2.set_facecolor("#111927")
    ax2.tick_params(colors="#CBD5E1", labelsize=8)
    for spine in ax2.spines.values():
        spine.set_color("#334155")

    tier_colors = ["#F8FAFC", "#FBBF24", "#38BDF8", "#34D399"]
    tier_labels = ["k=1 (1)", "k=2 (7)", "k=3 (19)", "k=4 (37)"]

    for tier in range(1, 5):
        r_ring = tier - 1
        pts_x, pts_y = [], []
        for q in range(-r_ring, r_ring + 1):
            for r in range(-r_ring, r_ring + 1):
                s = -q - r
                if max(abs(q), abs(r), abs(s)) == r_ring:
                    pts_x.append(np.sqrt(3.0) * (q + 0.5 * r))
                    pts_y.append(1.5 * r)
        ax2.scatter(pts_x, pts_y, color=tier_colors[tier - 1], s=36, label=tier_labels[tier - 1], zorder=4)

    ax2.set_xlim(-6.2, 6.2)
    ax2.set_ylim(-6.2, 6.2)
    ax2.set_aspect("equal")
    ax2.set_title("Orthographic Tiers H_k", color="#F8FAFC", fontsize=9.8, fontweight="bold")
    ax2.legend(loc="lower right", fontsize=7.2, facecolor="#0B111E", edgecolor="#334155", labelcolor="#F8FAFC")

    # --------------------------------------------------------------------------
    # Panel 3: Perspective Depth Tunnel (1/k Angular Foreshortening)
    # --------------------------------------------------------------------------
    ax3 = fig.add_subplot(1, 4, 3)
    ax3.set_facecolor("#111927")
    ax3.tick_params(colors="#CBD5E1", labelsize=8)
    for spine in ax3.spines.values():
        spine.set_color("#334155")

    # Receding hexagonal frames at integer shell depths k = 1..8
    for k in range(1, 9):
        scale = 1.0 / (0.65 + 0.35 * k)
        alpha = max(0.25, 1.05 - 0.1 * k)
        ax3.plot(scale * hx, scale * hy, color="#FBBF24", lw=1.6 * scale + 0.4, alpha=alpha)
        for ang in np.deg2rad([30, 150, 270]):
            ax3.plot([0, scale * np.cos(ang)], [0, scale * np.sin(ang)], color="#38BDF8", lw=0.8, alpha=0.35)

    ax3.set_xlim(-1.15, 1.15)
    ax3.set_ylim(-1.15, 1.15)
    ax3.set_aspect("equal")
    ax3.set_title("Perspective Depth (1/k Scale)", color="#F8FAFC", fontsize=9.8, fontweight="bold")

    # --------------------------------------------------------------------------
    # Panel 4: 3D Regular Tetrahedron (N = 4 Simplicial Closure)
    # --------------------------------------------------------------------------
    ax4 = fig.add_subplot(1, 4, 4, projection="3d")
    ax4.set_facecolor("#111927")
    ax4.xaxis.pane.fill = False
    ax4.yaxis.pane.fill = False
    ax4.zaxis.pane.fill = False
    ax4.tick_params(colors="#94A3B8", labelsize=7)

    verts = np.array([
        [1.0,  1.0,  1.0],
        [1.0, -1.0, -1.0],
        [-1.0, 1.0, -1.0],
        [-1.0, -1.0, 1.0]
    ]) / np.sqrt(3.0)

    for i, j in [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
        ax4.plot(
            [verts[i, 0], verts[j, 0]],
            [verts[i, 1], verts[j, 1]],
            [verts[i, 2], verts[j, 2]],
            color="#FBBF24",
            lw=2.0
        )

    ax4.scatter(verts[:, 0], verts[:, 1], verts[:, 2], color="#38BDF8", s=60, zorder=5)
    ax4.set_xlim(-0.85, 0.85)
    ax4.set_ylim(-0.85, 0.85)
    ax4.set_zlim(-0.85, 0.85)
    ax4.set_title("3D Tetrahedral Closure (N = 4)", color="#F8FAFC", fontsize=9.8, fontweight="bold")

    plt.tight_layout()
    plt.savefig("hex_perspective_3d.png", facecolor=fig.get_facecolor())
    print("Saved 4-panel isometric vs. perspective figure to: hex_perspective_3d.png")


if __name__ == "__main__":
    generate_hex_perspective_figure()
