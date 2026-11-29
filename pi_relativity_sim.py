"""
Pi Relativity: Interactive Simulation & Numerical Benchmark Suite
Companion Code for the Six-Part Treatise Series (Zenodo: communities/pi-relativity)
Author: James E. McClure (Independent Researcher, London, UK)

Requirements: numpy, matplotlib (standard scientific Python stack)
Run: python pi_relativity_sim.py
"""

import numpy as np
import matplotlib.pyplot as plt

# Fundamental geometric constant of Pi Relativity
EPSILON_0 = 2.0 * np.pi - 6.0  # Irreducible hexagonal chord-to-arc remainder (~0.283185307)


def centered_hexagonal(k):
    """Centered hexagonal number H_k = 3k(k-1) + 1."""
    return 3 * k * (k - 1) + 1


# ==============================================================================
# 1. DISCRETE GEOMETRY (Paper IV): Elliptical Perimeter Ansatz vs. Exact 4E(e)
# ==============================================================================
def exact_elliptic_perimeter(a, b, n_grid=20000):
    """High-precision numerical integration of 4a * E(e)."""
    e2 = 1.0 - (b / a) ** 2
    theta = np.linspace(0.0, 0.5 * np.pi, n_grid)
    integrand = np.sqrt(1.0 - e2 * np.sin(theta) ** 2)
    return 4.0 * a * np.trapezoid(integrand, theta)


def discrete_elliptic_perimeter(a, b):
    """Closed-form epsilon_0-scaled perimeter ansatz (Paper IV, Eq. 6)."""
    h = ((a - b) / (a + b)) ** 2
    r_rms = np.sqrt(0.5 * (a**2 + b**2))
    return (6.0 + EPSILON_0) * r_rms * (1.0 - (EPSILON_0 / (16.0 * np.pi)) * h)


def run_geometry_benchmark():
    print("=" * 72)
    print("1. DISCRETE GEOMETRY BENCHMARK (Paper IV: Elliptical Perimeter Ansatz)")
    print(f"   Fundamental Remainder epsilon_0 = 2*pi - 6 = {EPSILON_0:.9f}")
    print("-" * 72)
    print(f"{'b (a=1)':>10} | {'Eccentricity e':>14} | {'Exact 4E(e)':>12} | {'P_discrete':>12} | {'Rel. Error':>10}")
    print("-" * 72)

    eccentricities = [0.0, 0.50, 0.80, 0.90, 0.99]
    for e in eccentricities:
        b = np.sqrt(1.0 - e**2)
        p_exact = exact_elliptic_perimeter(1.0, b)
        p_disc = discrete_elliptic_perimeter(1.0, b)
        rel_err = 100.0 * (p_disc - p_exact) / p_exact
        print(f"{b:10.6f} | {e:14.3f} | {p_exact:12.6f} | {p_disc:12.6f} | {rel_err:+9.3f}%")
    print()


# ==============================================================================
# 2. THREE-BODY GRAVITATION (Paper V): Singularity-Free Triple Close Encounter
# ==============================================================================
def shared_strain_potential(r_list, rs_list):
    """
    Multiplicative shared strain potential (Paper V, Eq. 7):
    Phi_shared = 0.5 * [1 - prod_j (1 - R_s,j / r_j)], strictly bounded <= 0.5.
    """
    retention = 1.0
    for r, rs in zip(r_list, rs_list):
        r_eff = max(r, 1.01 * rs)  # Minimum simplicial lattice spacing floor
        phi_j = rs / (2.0 * r_eff)
        retention *= max(0.0, 1.0 - 2.0 * phi_j)
    return 0.5 * (1.0 - retention)


def simulate_triple_encounter():
    print("=" * 72)
    print("2. THREE-BODY TRIPLE CLOSE-ENCOUNTER BENCHMARK (Paper V, Section 4.2)")
    print("-" * 72)

    # Units: R_s = 1.0, c = 1.0
    rs = 1.0
    beta_inf = 0.10
    r_vals = [1.01 * rs, 1.01 * rs, 2.00 * rs]

    # Individual potentials
    phis = [rs / (2.0 * r) for r in r_vals]
    phi_newt = sum(phis)
    v_newt = np.sqrt(beta_inf**2 + 2.0 * phi_newt)

    # Pi Relativity saturating shared ledger
    phi_shared = shared_strain_potential(r_vals, [rs, rs, rs])
    v_peak = np.sqrt(1.0 - (1.0 - beta_inf**2) * (1.0 - 2.0 * phi_shared))

    print(f"   Individual potentials: Phi_1 = {phis[0]:.6f}, Phi_2 = {phis[1]:.6f}, Phi_3 = {phis[2]:.6f}")
    print(f"   Newtonian Linear Sum : Phi_Newt   = {phi_newt:.6f}  --> v_Newt / c = {v_newt:.4f} (SUPERLUMINAL!)")
    print(f"   Pi Relativity Shared : Phi_shared = {phi_shared:.6f}  --> v_peak / c = {v_peak:.6f} (< 1, BOUNDED)")
    print()

    # Simulate trajectory of a test chiral knot threading between two compact cores + perturber
    cores = np.array([[-0.505, 0.0], [0.505, 0.0], [0.0, 2.00]])
    pos = np.array([-3.5, 0.08])
    vel = np.array([0.22, -0.01])
    dt = 0.01
    steps = 3200

    traj = np.zeros((steps, 2))
    speeds = np.zeros(steps)

    for step in range(steps):
        traj[step] = pos
        dists = [np.linalg.norm(pos - c_pos) for c_pos in cores]
        phi_loc = shared_strain_potential(dists, [rs, rs, rs])

        # Effective refractive index n_grav = 1 / (1 - 2*Phi_shared)
        n_grav = 1.0 / max(1e-4, 1.0 - 2.0 * phi_loc)
        grad_n = np.zeros(2)
        for c_pos, d in zip(cores, dists):
            d_eff = max(d, 1.01 * rs)
            grad_n += -(rs / (d_eff**2)) * (pos - c_pos) / d_eff

        # Geodesic refraction update bounded strictly below c = 1
        acc = (grad_n / (n_grav**2)) * (1.0 - np.dot(vel, vel))
        vel = vel + acc * dt
        speed = np.linalg.norm(vel)
        if speed >= 0.9999:
            vel = vel * (0.9999 / speed)
        pos = pos + vel * dt
        speeds[step] = np.linalg.norm(vel)

    return cores, traj, speeds


# ==============================================================================
# 3. DISCRETE THERMODYNAMICS (Paper VI): 8-Cell Cluster & Horizon Area Scaling
# ==============================================================================
def run_thermodynamics_simulation():
    print("=" * 72)
    print("3. DISCRETE THERMODYNAMICS & HORIZON SCALING (Paper VI)")
    print("-" * 72)

    # 8-cell cluster (k=2: H_1 + H_2 = 1 + 7 = 8 tetrahedral cells)
    n_cells = centered_hexagonal(1) + centered_hexagonal(2)
    temps = np.linspace(0.05, 4.0, 80)  # k_B * T in units of eps_min
    mean_e_per_cell = 1.0 / (np.exp(1.0 / temps) - 1.0)

    # Horizon lattice scale calibration (Paper VI, Eq. 10)
    l_origins_over_lp = np.sqrt(3.0 * np.log(2.0) / np.pi)
    print(f"   Minimal cluster size (k=2): N_cells = H_1 + H_2 = {n_cells} tetrahedral cells")
    print(f"   High-T equipartition check (k_B*T = 4.0): <E>/N_cells = {mean_e_per_cell[-1]:.4f} (approaches k_B*T)")
    print(f"   Low-T freeze-out check    (k_B*T = 0.1): <E>/N_cells = {mean_e_per_cell[1]:.6f} (exponential suppression)")
    print(f"   Calibrated lattice floor  : l_origins / l_Planck = {l_origins_over_lp:.6f}")
    print("=" * 72)

    return temps, mean_e_per_cell


# ==============================================================================
# 4. GENERATE SUMMARY VISUALIZATION
# ==============================================================================
def generate_summary_figure(cores, traj, speeds, temps, mean_e_per_cell):
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5), dpi=150)
    fig.patch.set_facecolor("#0B111E")

    for ax in axes:
        ax.set_facecolor("#111927")
        ax.tick_params(colors="#CBD5E1", labelsize=9)
        for spine in ax.spines.values():
            spine.set_color("#334155")

    # Panel A: Triple Close-Encounter Singularity-Free Trajectory
    ax0 = axes[0]
    ax0.plot(traj[:, 0], traj[:, 1], color="#38BDF8", lw=1.8, label="Chiral knot trajectory")
    ax0.scatter(cores[:, 0], cores[:, 1], color="#F59E0B", s=90, zorder=5, label="Compact cores ($R_s$)")
    for c_pos in cores:
        circle = plt.Circle(c_pos, 1.0, color="#F59E0B", fill=False, ls="--", lw=1.0, alpha=0.6)
        ax0.add_patch(circle)
    ax0.set_title("Paper V: Singularity-Free 3-Body Flyby", color="#F8FAFC", fontsize=10.5, fontweight="bold")
    ax0.set_xlabel("x / R_s", color="#CBD5E1", fontsize=9)
    ax0.set_ylabel("y / R_s", color="#CBD5E1", fontsize=9)
    ax0.set_xlim(-3.2, 3.2)
    ax0.set_ylim(-2.2, 2.8)
    ax0.legend(loc="lower right", fontsize=8, facecolor="#0B111E", edgecolor="#334155", labelcolor="#F8FAFC")

    # Panel B: Discrete Equipartition & Low-T Freeze-Out (8-Cell Cluster)
    ax1 = axes[1]
    ax1.plot(temps, mean_e_per_cell, color="#FBBF24", lw=2.2, label="Discrete ledger $<E>/N_{\\mathrm{cells}}$")
    ax1.plot(temps, temps, color="#94A3B8", ls="--", lw=1.2, label="Classical equipartition ($k_B T$)")
    ax1.set_title("Paper VI: 8-Cell Discrete Equipartition", color="#F8FAFC", fontsize=10.5, fontweight="bold")
    ax1.set_xlabel("Temperature $k_B T / \\varepsilon_{\\mathrm{min}}$", color="#CBD5E1", fontsize=9)
    ax1.set_ylabel("Mean Energy per Cell $\\langle E \\rangle / N_{\\mathrm{cells}}$", color="#CBD5E1", fontsize=9)
    ax1.legend(loc="upper left", fontsize=8, facecolor="#0B111E", edgecolor="#334155", labelcolor="#F8FAFC")

    # Panel C: Horizon Area-Law Scaling H_k vs. 3*(R/l_origins)^2
    ax2 = axes[2]
    k_vals = np.arange(1, 31)
    h_vals = centered_hexagonal(k_vals)
    asymp_vals = 3.0 * (k_vals**2)
    ax2.plot(k_vals, h_vals, "o-", color="#34D399", markersize=3.5, lw=1.5, label="Exact shell nodes $H_k = 3k(k-1)+1$")
    ax2.plot(k_vals, asymp_vals, "--", color="#F87171", lw=1.4, label="Area scaling $3(R_s/\\ell_{\\mathrm{origins}})^2$")
    ax2.set_title("Paper VI: Horizon Area-Law Scaling", color="#F8FAFC", fontsize=10.5, fontweight="bold")
    ax2.set_xlabel("Radial Shell Tier $k = R_s / \\ell_{\\mathrm{origins}}$", color="#CBD5E1", fontsize=9)
    ax2.set_ylabel("Boundary Degrees of Freedom $N_{\\mathrm{boundary}}$", color="#CBD5E1", fontsize=9)
    ax2.legend(loc="upper left", fontsize=8, facecolor="#0B111E", edgecolor="#334155", labelcolor="#F8FAFC")

    plt.tight_layout()
    plt.savefig("pi_relativity_benchmarks.png", facecolor=fig.get_facecolor())
    print("Saved 3-panel visual summary to: pi_relativity_benchmarks.png")


if __name__ == "__main__":
    run_geometry_benchmark()
    cores, traj, speeds = simulate_triple_encounter()
    temps, mean_e_per_cell = run_thermodynamics_simulation()
    generate_summary_figure(cores, traj, speeds, temps, mean_e_per_cell)
