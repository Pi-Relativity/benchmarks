# Pi Relativity: The Transcendental Arithmetic of the Cosmos (`v1.2.0`)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Pi-Relativity/pi-relativity/blob/main/Pi_Relativity_Interactive_Lab.ipynb)


**Treatise Archive:** [Zenodo Pi Relativity Community](https://zenodo.org/communities/pi-relativity)· **License:** [MIT](LICENSE) · **Python:** 3.9+

**Author:** James E. McClure (London, United Kingdom)  

---

## Overview

*Pi Relativity* is a seven-paper theoretical physics treatise and open-source numerical benchmark suite deriving relativistic kinematics, quantized electromagnetism, three-dimensional spatial geometry, singularity-free multi-body gravitation, discrete statistical thermodynamics, and observational cosmology from a single geometric invariant: the irreducible circumferential closure remainder

$$\epsilon_0 = 2\pi - 6 \approx 0.283185307179586$$

on a discrete hexagonal-simplicial lattice with constant fundamental separation $\ell_{\mathrm{origins}} > 0$, synchronous ledger clock tick $\Delta t_{\mathrm{origins}} > 0$, and invariant cursor speed $c \equiv \ell_{\mathrm{origins}} / \Delta t_{\mathrm{origins}}$.

---

## Complete Seven-Paper Treatise Reading Order

All seven papers are published open-access in the [Zenodo Pi Relativity Community](https://zenodo.org/communities/pi-relativity):

| Paper | Title | Core Derivations & Benchmarks | Zenodo Archive |
| :--- | :--- | :--- | :--- |
| **Paper I** | *The Transcendental Arithmetic of the Cosmos* | Invariant cursor budget ($v_{\mathrm{trans}}^2 + v_{\mathrm{internal}}^2 = c^2(1 - 2\Phi_{\mathrm{shared}})$), Lorentz time dilation, and gravitational clock slowing | [DOI: 10.5281/zenodo.24122393](https://doi.org/10.5281/zenodo.24122393) |
| **Paper II** | *The Electrodynamics of Pi Relativity* | Chiral Phase Bifurcation and the Geometric Origin of Elementary Charge | [DOI: 10.5281/zenodo.24186349](https://doi.org/10.5281/zenodo.24186349) |
| **Paper III** | *Magnetism and the Lorentz Force in Pi Relativity* | Chiral Phase Circulation, Non-Thermal Residual Strain, and Transverse Cursor-Latency Torque | [DOI: 10.5281/zenodo.24407631](https://doi.org/10.5281/zenodo.24407631) |
| **Paper IV** | *The Discrete Geometry of Pi Relativity* | Transcendental Remainder ε₀ = 2π − 6, Hexagonal–Simplicial Closure, and Bounded Cursor Kinematics | [DOI: 10.5281/zenodo.24573357](https://doi.org/10.5281/zenodo.24573357) |
| **Paper V** | *The Gravitational Three-Body Problem in Pi Relativity* | Singularity-Free Simplicial Refraction, Shared Volumetric Strain Ledgers, and Bounded Multi-Body Dynamics | [DOI: 10.5281/zenodo.24573546](https://doi.org/10.5281/zenodo.24573546) |
| **Paper VI** | *The Discrete Thermodynamics of Pi Relativity* | Countable Simplicial Microstates, Irreversible ε₀ Dispersal, and Horizon Area-Law Entropy | [DOI: 10.5281/zenodo.24632587](https://doi.org/10.5281/zenodo.24632587) |
| **Paper VII** | *The Discrete Cosmology of Pi Relativity* | 3D $(x,y,z)$ whole-perimeter shell cloning ($1+z = k_{\mathrm{obs}}/k_{\mathrm{emit}}$), Type Ia supernova $\mu_{\Pi}(z)$ without dark energy, Hubble tension ($+8.1\%$), CMB sound horizon ($\ell_1 \approx 220$), and flat galaxy rotation curves ($a_0 = cH_0\epsilon_0/2\pi$) |[DOI: 10.5281/zenodo.24805474](https://doi.org/10.5281/zenodo.24805474) |

---

## Repository Contents (`v1.2.0`)

* **`Pi_Relativity_Interactive_Labs.ipynb`** — Interactive Google Colab / Jupyter notebook featuring five dark-themed visual labs with live parameter sliders:
  * **Lab 1:** Invariant Cursor Budget & Relativistic Time Dilation
  * **Lab 2:** Discrete Elliptical Orbits & Closed-Form $\epsilon_0$ Perimeter Ansatz
  * **Lab 3:** Singularity-Free Multi-Body Gravitation & $\Phi_{\mathrm{shared}} \le 1/2$ Horizon Saturation
  * **Lab 4:** Centered-Hexagonal Shell Entropy ($H_k = 3k(k-1)+1$) & Arrow of Time
  * **Lab 5 (`NEW in v1.2.0`):** Discrete Cosmology Explorer — 3D $(x,y,z)$ Simplicial Shell Cloning, Type Ia Supernova Distance Modulus $\mu_{\Pi}(z)$ vs. $\Lambda$CDM, and Spiral Galaxy Rotation Curves Without Dark Matter
* **`cosmology_benchmarks.py` (`NEW in v1.2.0`)** — Standalone numerical verification script reproducing all analytical limits and Tables 1–2 from *Paper VII*:
  * 3D cuboctahedral shell counts $S_{3\mathrm{D}}(k) = 10(k-1)^2 + 2$ vs. 2D centered-hexagonal projections $H_k = 3k(k-1)+1$
  * Local supervoid Hubble tension ratio ($H_{0,\mathrm{local}}/H_{0,\mathrm{CMB}} \approx 1.081$)
  * Type Ia supernova luminosity distance $d_{L,\Pi}(z)$ and distance modulus $\mu_{\Pi}(z)$ matching flat $\Lambda$CDM within $|\Delta\mu| \le 0.04\,\mathrm{mag}$ across $z \in [0.01, 1.50]$
  * Exponential spiral galaxy rotation curve ($M_b = 5.0 \times 10^{10}\,M_\odot$, $R_d = 3.0\,\mathrm{kpc}$) locking onto the baryonic Tully–Fisher plateau $v_{\mathrm{flat}} = (G M_b a_0)^{1/4} \approx 151.3\,\mathrm{km/s}$ at $a_0 = cH_0(\epsilon_0/2\pi) \approx 1.03 \times 10^{-10}\,\mathrm{m\,s^{-2}}$
* **Core Benchmark Scripts (`v1.0.0–v1.1.0`)** — Numerical verification scripts for Papers I–VI (relativistic kinematics, elliptical orbital perimeters, three-body flyby stability, GPS relativistic offsets, and discrete horizon combinatorics).

---

## Quickstart

### Option 1: Run Interactively in Google Colab (Zero Setup)
Click the **Open In Colab** badge at the top of this page and run **Labs 1–5** directly in your browser.

### Option 2: Run Locally
```bash
git clone https://github.com
cd pi-relativity
pip install numpy matplotlib ipywidgets
python cosmology_benchmarks.py
```

---

## Citation

If you reference the *Pi Relativity* treatise or software suite, please cite:

```bibtex
@misc{mcclure2026pirelativity,
  author       = {McClure, James E.},
  title        = {Pi Relativity: The Transcendental Arithmetic of the Cosmos (Papers I--VII \& Interactive Benchmark Suite v1.2.0)},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24658117},
  url          = {https://zenodo.org}
}
```

---

## License

All papers and code in this repository are released under the [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org) license.
