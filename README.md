[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Pi-Relativity/pi-relativity-sim/blob/main/Pi_Relativity_Interactive_Lab.ipynb)

# Pi Relativity: Interactive Numerical Benchmarks & Lattice Simulations

[!10.5281/zenodo.24658119 (https://zenodo.org)](https://doi.org)
[![Zenodo Community](https://shields.io)](https://zenodo.org)
[![License: MIT](https://shields.io)](LICENSE)
[![Python 3.9+](https://shields.io)](https://python.org)


Companion simulation suite and numerical benchmark code for the six-part ***Pi Relativity*** treatise series by **James E. McClure** (Independent Researcher, London, United Kingdom).

Grounded in the **Axiom of Fundamental Discreteness** ($\ell_{\mathrm{origins}} > 0$, $\Delta t_{\mathrm{origins}} > 0$) and the **Invariant Cursor Axiom** ($c = \ell_{\mathrm{origins}} / \Delta t_{\mathrm{origins}}$), *Pi Relativity* replaces infinitely divisible continua with a bounded six-fold hexagonal to regular-tetrahedral ($N = 4$) simplicial ledger governed by the irreducible transcendental perimeter remainder:

$$\epsilon_0 = 2\pi - 6 \approx 0.283185307$$

---

## Quick Start

### 1. Install Dependencies
Only standard scientific Python libraries (`numpy` and `matplotlib`) are required:

```bash
pip install numpy matplotlib
```

### 2. Run the Benchmark Suite
```bash
python pi_relativity_sim.py
python benchmarks_mainstream.py
python hex_perspective_3d.py
```

1. **`pi_relativity_sim.py`:** Reproduces exact numerical tables from Papers IV–VI (elliptical perimeter ansatz, singularity-free three-body flyby, and 8-cell discrete equipartition).

* **Discrete Geometry (Paper IV):** Benchmarks the closed-form $\epsilon_0$-scaled elliptical perimeter ansatz against the exact complete elliptic integral $4E(e)$ across eccentricities $e \in [0, 0.99]$.
 * **Singularity-Free Three-Body Gravitation (Paper V):** Simulates a simultaneous triple close encounter ($\beta_\infty = 0.10$, $r_1 = r_2 = 1.01\,R_s$, $r_3 = 2.00\,R_s$), contrasting Newtonian unphysical superluminal divergence ($v_{\mathrm{Newt}}/c = 1.578$) against *Pi Relativity*'s saturating shared strain potential ($\Phi_{\mathrm{shared}} = 0.499975 < \tfrac{1}{2}$, $v_{\mathrm{peak}}/c = 0.999976 < 1$).
  * **Discrete Thermodynamics & Horizon Area Scaling (Paper VI):** Computes exact discrete equipartition and low-temperature freeze-out on an 8-cell ($k = 2$, $H_1 + H_2 = 8$) tetrahedral cluster, alongside centered-hexagonal horizon area scaling ($H_{k_s} = 3k_s(k_s-1)+1 \propto A/\ell_{\mathrm{origins}}^2$).
2. **`benchmarks_mainstream.py`:** Verifies weak-field equivalence against Mercury's perihelion precession (`42.98"/cy`), solar limb light deflection (`1.7505"`), and GPS relativistic clock offset (`+38.6 us/day`).
3. **`hex_perspective_3d.py`:** Visualizes the `2 : sqrt(3)` isometric cube projection, outer `2*pi*R` Circle of Light, concentric shell tiers (`H_k`), and 3D tetrahedral (`N = 4`) buckling.


---

## The Six-Part Treatise Series

All six preprints are archived with open-access DOIs in the **[Pi Relativity Zenodo Community](https://zenodo.org/communities/pi-relativity):**

1. **Paper I — Foundational Treatise:** *Pi Relativity: The Transcendental Arithmetic of the Cosmos* (`10.5281/zenodo.24122393`)
2. **Paper II — Electrodynamics:** *The Electrodynamics of Pi Relativity: Chiral Phase Bifurcation and the Geometric Origin of Elementary Charge* (`10.5281/zenodo.24186349`)
3. **Paper III — Magnetostatics:** *Magnetism and the Lorentz Force in Pi Relativity: Chiral Phase Circulation, Non-Thermal Residual Strain, and Transverse Cursor-Latency Torque* (`10.5281/zenodo.24407631`)
4. **Paper IV — Discrete Geometry:** *The Discrete Geometry of Pi Relativity: Transcendental Remainder $\epsilon_0 = 2\pi - 6$, Hexagonal–Simplicial Closure, and Bounded Cursor Kinematics* (`10.5281/zenodo.24573357`)
5. **Paper V — Three-Body Gravitation:** *The Gravitational Three-Body Problem in Pi Relativity: Singularity-Free Simplicial Refraction, Shared Volumetric Strain Ledgers, and Bounded Multi-Body Dynamics* (`10.5281/zenodo.24573547`)
6. **Paper VI — Discrete Thermodynamics:** *The Discrete Thermodynamics of Pi Relativity: Countable Simplicial Microstates, Irreversible $\epsilon_0$ Dispersal, and Horizon Area-Law Entropy* (Available in the [Zenodo Community](https://zenodo.org/communities/pi-relativity)

---

## Citation

If you use or build upon this simulation code or the underlying discrete ledger framework, please cite:

```bibtex
@misc{McClure2026_PiRelativitySim,
  author       = {McClure, James E.},
  title        = {Pi Relativity: Interactive Numerical Benchmarks and Lattice Simulations},
  year         = {2026},
  publisher    = {GitHub / Zenodo},
  doi          = {10.5281/zenodo.24658119},
  howpublished \(= {\url{https://zenodo.org}} \)}
```
