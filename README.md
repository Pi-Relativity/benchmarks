# Pi Relativity Simulation Suite
Light as a Zero-Chirality Tick Ripple & Discrete Electrodynamics (v1.5.0)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Pi-Relativity/benchmarks/blob/main/Pi_Relativity_Interactive_Lab.ipynb)


**Treatise Archive:** [Zenodo Pi Relativity Community](https://zenodo.org/communities/pi-relativity)· **License:** [MIT](LICENSE) · **Python:** 3.9+

---
Official computational verification suite accompanying the **Pi Relativity Research Series (Papers I–X)** by James E. McClure. All simulations derive physical observables directly from rigid $N=4$ tetrahedral ledger geometry, an irreducible angular closure residual $\varepsilon_0$, and finite discrete microstate counting—without assuming smooth spacetime manifolds or continuous Hilbert spaces as primary axioms.

---

## Key Numerical Benchmarks Verified in Lab 8 (Paper X)

Running **Lab 8** executes the four primary numerical benchmarks establishing light as a zero-chirality tick ripple ( 𝜒=0 ) on the close-packed  𝑁=4  tetrahedral–cuboctahedral vacuum ledger:
  * **Invariance of $c$ & Null Proper Time ($\Delta\tau = 0$):** Proves that pairing opposite half-turn chiral defects ($+\varepsilon_0/2$ and $-\varepsilon_0/2$) yields $\chi = 0$ and zero internal pocket-flip drag ($\theta_m = 0$), locking propagation at $v = 1.000000\,c$ without synchronization latency.
  * **Spin-$1/2$ Seam Fusion & Quantum Indistinguishability:** Shows how $e^{+i\pi}\cdot e^{-i\pi} = (-1)(-1) = +1$ fuses two $4\pi$ spin-$1/2$ half-twists into a $2\pi$-periodic spin-$1$ boson, while memoryless arrival-only ledger updates generate quantum indistinguishability.
  * **Transverse Vacuum / Longitudinal Shell Duality:** Proves that vacuum seam cancellation ($\nabla_{\mathrm{disc}}\cdot\mathbf{E} = 0$) forbids longitudinal photon modes in free space, whereas trapping a ripple inside a screened cuboctahedral shell ($s > 0$) restores the third massive polarization.
  * **Second-Order Discrete Maxwell Equations & Earned Uncertainty Floor:** Recovers Maxwell's curl and Poynting transport laws to $\mathcal{O}(\Delta x^2, \Delta t^2)$ with exact $\nabla_{\mathrm{disc}}\cdot\mathbf{B} = 0$ ($0.00 \times 10^0$), Malus's law to $4.44 \times 10^{-16}$, Laplace Gaussian minimum uncertainty $\Delta x\,\Delta k = 0.500000$ ($\Delta x\,\Delta p \ge \hbar/2 = h/(4\pi)$), and frustration-free integer cuboctahedral eigenvalues $\{0, 2, 4, 6\}$.

---

## Overview of Interactive Labs (`Labs 1–8`)

| Lab | Companion Paper(s) | Core Physics & Discrete Ledger Verification |
| :--- | :--- | :--- |
| **Lab 1** | Papers I–II | **Angular Closure & Irreducible Phase Residual ($\varepsilon_0$):** Discrete polygonal-to-circular closure discrepancy and tetrahedral bond geometry. |
| **Lab 2** | Papers II–III | **Discrete Kinematics & Relativistic Interval:** Step-by-step light-cone propagation ($c = \Delta x / \Delta t$) and Lorentz factor emergence from ledger ticks. |
| **Lab 3** | Paper IV | **Residual Strain & Classical Force Laws:** Inverse-square radial strain dilution across concentric close-packed ledger shells. |
| **Lab 4** | Papers V–VI | **Finite Microstate Thermodynamics & Horizon Scaling:** Discrete equipartition on an 8-cell ($k=2$) cluster and centered-hexagonal horizon area scaling ($H_k = 3k(k-1)+1$). |
| **Lab 5** | Paper VII | **Discrete Cosmology Explorer:** 3D close-packed shell cloning ($H_k = 10k^2 + 2$), Type Ia supernova Hubble-diagram area dilution $(1+z)^{-2}$, and outer-shell galactic rotation curves. |
| **Lab 6** | Paper VIII | **Chiral Knot Statistics, Spin-$\frac{1}{2}$, & Discrete Dirac Walk:** $4\pi$ ($720^\circ$) spinor return, plaquette exchange antisymmetry ($e^{i\pi} = -1$), Fermi–Dirac vs. Bose–Einstein microstate enumeration ($\lvert\Phi_{\mathrm{cell}}\rvert \le \varepsilon_0/2$), and unitary $(1+1)\mathrm{D}$ Dirac wavepacket evolution. |
| **Lab 7** | Paper IX | **Atomic Shell Structure ($2n^2$) & Chiral Entanglement:** Enumerates Periodic Table shells ($2, 8, 18, 32, 50$) and $+4$ sub-shell increments ($4l+2$), verifies the cuboctahedral sector identity $H_n = 5C(n) + 2$, solves discrete radial strain eigenvalues, and simulates $100{,}000$ entangled singlet pairs ($\chi_A + \chi_B = 0$, CHSH $S = 2\sqrt{2} \approx 2.828$). |
| **Lab 8** | Paper X | **Zero-Chirality Tick Ripples, Discrete Maxwell & Uncertainty Floor:** Verifies source-independent propagation ($v = 1.000000\,c$, $\Delta\tau = 0$), Malus's law ($\max|\Delta I| = 4.44\times 10^{-16}$), second-order staggered Maxwell wave packets ($\nabla_{\mathrm{disc}}\cdot\mathbf{B} = 0$), Laplace Gaussian minimum uncertainty ($\Delta x\,\Delta k = 0.500000 \leftrightarrow \hbar/2$), and polyhedral standing-wave spectra ($\{0,2,4,6\}$ cuboctahedral eigenvalues). |

---

## Quick Start

1. **Run in Google Colab (Recommended):** Click the **Open In Colab** badge above and select **Runtime → Run all** to execute Labs 1–8 and generate all publication figures.
2. **Run Locally:**
   ```bash
   git clone https://github.com
   cd benchmarks
   pip install numpy matplotlib scipy jupyter
   jupyter notebook Pi_Relativity_Interactive_Lab.ipynb
   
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
| **Paper VIII** | *The Discrete Origin of the Pauli Principle in Pi Relativity: Chiral Knot Statistics and Spin-1/2 Emergence* | Derives $4\pi$ ($720^\circ$) spinor return, plaquette exchange antisymmetry ($e^{i\pi} = -1$), Pauli exclusion ($\lvert\Phi_{\mathrm{cell}}\rvert \le \varepsilon_0/2$), Fermi–Dirac vs. Bose–Einstein statistics, and the discrete unitary Dirac walk from binary chiral defects ($\pm\varepsilon_0/2$) on $N=4$ tetrahedral cells. |[DOI: 10.5281/zenodo.24993214](https://doi.org/10.5281/zenodo.24993214) |
| **Paper IX** | *Atomic Shell Structure and Chiral Entanglement in Pi Relativity: Discrete Origin of the Periodic Table and Bell Correlations* | Derives $2n^2$ Periodic Table shells, $+4$ sub-shell steps ($4l+2$), $H_n = 5C(n)+2$ cuboctahedral sector partitioning, $Z_{\mathrm{eff}}$ strain screening, and CHSH Bell violations ($S = 2\sqrt{2}$) from $\chi_A + \chi_B = 0$ conservation without superluminal signaling. | [DOI: 10.5281/zenodo.25077071](https://doi.org/10.5281/zenodo.25077071)|
| **Paper X** | *Light as a Zero-Chirality Tick Ripple in Pi Relativity: Discrete Electrodynamics, Null Proper Time, and the Double-Cover Uncertainty Floor* | Derives $c = \Delta x / \Delta t$ invariance and null proper time ($\Delta\tau = 0$) from $\chi = 0$ seam fusion ($e^{+i\pi}\cdot e^{-i\pi} = +1$), arrival-only quantum indistinguishability, transverse vacuum vs.\ longitudinal shell polarization duality, second-order discrete Maxwell Poynting flux ($\nabla_{\mathrm{disc}}\cdot\mathbf{B} = 0$), and the two-stage uncertainty bound $\Delta x\,\Delta p \ge \hbar/2 = h/(4\pi)$. | [DOI: 10.5281/zenodo.25168157](https://doi.org/10.5281/zenodo.25077071) |

---

## Citation

If you reference the *Pi Relativity* treatise or software suite, please cite:

```bibtex
@misc{mcclure2026pirelativity,
  author       = {McClure, James E.},
  title        = {Pi Relativity: The Transcendental Arithmetic of the Cosmos (Papers I--X \& Interactive Benchmark Suite v1.5.0)},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24658117},
  url          = {https://zenodo.org}
}
```

---

## License

All papers and code in this repository are released under the [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org) license.
