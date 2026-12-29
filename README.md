# Pi Relativity Simulation Suite (2.1.0)
Numerical verification labs and benchmark figures accompanying the **Pi Relativity Research Series** by **James E. McClure** 

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Pi-Relativity/benchmarks/blob/main/Pi_Relativity_Interactive_Lab.ipynb)


**Treatise Archive:** [Zenodo Pi Relativity Community](https://zenodo.org/communities/pi-relativity)· **License:** [MIT](LICENSE) · **Python:** 3.9+

---

## Overview

The Pi Relativity framework derives relativistic kinematics, discrete electrodynamics, black-hole horizon entropy ($H_k = 10k^2 + 2$), spin-$1/2$ double-cover periodicity ($4\pi$), atomic sub-shell capacities ($C(n) = 2n^2$), zero-chirality light ripples ($\chi = 0$, $\Delta\tau = 0$), and screened polyhedral confinement ($0 < s \le 1$) from a discrete $N = 4$ tetrahedral–cuboctahedral cellular ledger.

---

### Key Numerical Benchmarks Verified in Lab 14 (Paper XVI)

| Observable / Quantity | $N=4$ Ledger Derivation | Predicted | Empirical / SM Benchmark | Rel. Error |
| :--- | :--- | :---: | :---: | :---: |
| **Higgs Boson Mass ($M_H$)** | $\tfrac{v}{2}\left(1 + \tfrac{3}{5}\epsilon_{\mathrm{proj}}\right)$ | $125.21\ \mathrm{GeV}$ | $125.20 \pm 0.11\ \mathrm{GeV}$ (PDG) | $0.01\%$ |
| **Higgs Quartic Coupling ($\lambda_H$)** | $\tfrac{1}{8}\left(1 + \tfrac{3}{5}\epsilon_{\mathrm{proj}}\right)^2$ | $0.12929$ | $0.12928$ (SM) | $0.01\%$ |
| **Trilinear Self-Coupling Modifier ($\kappa_\lambda$)** | $1 + \tfrac{1}{5}\epsilon_{\mathrm{proj}}$ | $1.00568$ | $1.00$ (SM) | $+0.57\%$ |
| **Higgs Total Decay Width ($\Gamma_H$)** | $\sum_i \Gamma(H \to X_i)$ ($10{,}000$-sample MC) | $4.099 \pm 0.012\ \mathrm{MeV}$ | $4.070 \pm 0.040\ \mathrm{MeV}$ (LHCHWG) | $0.71\%$ |
| **$\mathrm{BR}(H \to b\bar{b})$** | $m_b = 4.181\ \mathrm{GeV}$ | $58.11\%$ | $58.24\%$ | $0.22\%$ |
| **$\mathrm{BR}(H \to WW^*)$** | $M_W = 80.321\ \mathrm{GeV}$ | $21.55\%$ | $21.37\%$ | $0.84\%$ |
| **$\mathrm{BR}(H \to gg)$** | Top/bottom loop ($m_t, m_b$) | $8.18\%$ | $8.19\%$ | $0.12\%$ |
| **$\mathrm{BR}(H \to \tau^+\tau^-)$** | $m_\tau = 1.7784\ \mathrm{GeV}$ | $6.25\%$ | $6.27\%$ | $0.32\%$ |
| **$\mathrm{BR}(H \to c\bar{c})$** | $m_c = 1.270\ \mathrm{GeV}$ | $2.88\%$ | $2.89\%$ | $0.35\%$ |
| **$\mathrm{BR}(H \to ZZ^*)$** | $M_Z = 91.193\ \mathrm{GeV}$ | $2.64\%$ | $2.62\%$ | $0.76\%$ |
| **$\mathrm{BR}(H \to \gamma\gamma)$** | $W/t$ loop interference | $2.265 \times 10^{-3}$ | $2.270 \times 10^{-3}$ | $0.22\%$ |
| **$\mathrm{BR}(H \to Z\gamma)$** | $W/t$ loop interference | $1.542 \times 10^{-3}$ | $1.533 \times 10^{-3}$ | $0.59\%$ |
| **$\mathrm{BR}(H \to \mu^+\mu^-)$** | $m_\mu = 105.67\ \mathrm{MeV}$ | $2.177 \times 10^{-4}$ | $2.176 \times 10^{-4}$ | $0.05\%$ |
| **Cosmic Baryon-to-Photon Ratio ($\eta_B$)** | $\kappa_{\mathrm{sph}}\,J_{\mathrm{CP}}$ ($\delta_{\mathrm{CP}} = \arccos\tfrac{5}{12}$) | $6.18 \times 10^{-10}$ | $(6.12 \pm 0.04) \times 10^{-10}$ (Planck) | $1.0\%$ |
| **Light-Quark Mass Ratio ($m_u / m_d$)** | $\tfrac{4}{9(1 - \epsilon_{\mathrm{proj}})}$ | $0.4574$ | $0.465 \pm 0.024$ (FLAG) | $0.3\sigma$ |
| **Custodial Top Loop Shift ($\Delta\rho_t$)** | $3 G_F m_t^2 / (8\sqrt{2}\pi^2)$ | $+0.00932$ | $+0.00934$ (SM) | $0.26\%$ |
| **Discrete UV Cell Cutoff ($\Lambda_{\mathrm{cell}}$)** | $v / \epsilon_{\mathrm{proj}}^2$ ($\lambda_H(\Lambda_{\mathrm{cell}}) = +0.0054 > 0$) | $305.1\ \mathrm{TeV}$ | Vacuum stable ($< 488.0\ \mathrm{TeV}$) | Exact |


---

## Overview of Interactive Labs (`Labs 1–14`)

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
| **Lab 9** | Paper XI | **Polyhedral Screening Shells, Negative Effective Mass & $5:1$ Matter Partition:** Contrasts cuboctahedral ($\{0,2,4,6\}$) vs. dodecahedral ($3\pm\sqrt{5}$, $\omega_+/\omega_- = \phi^2 = 2.618034$) partial screening ($0 \le s \le 1$), maps refractive slowdown ($n_{\mathrm{eff}} = 1.723 \to 55.426$), verifies Brillouin zone-edge negative effective mass ($m_{\mathrm{eff}} < 0$), models Bragg-elongated dispersion ($m_{\mathrm{eff}}^{-1}: +0.8177 \to -0.1552$), confirms horizon trapping ($s \to 1 \implies v_g \to 0$), and verifies the $5:1$ cosmic sector split ($H_n = 5\,C(n) + 2$). |
| **Lab 10** | Paper XII | **Cosmological Projection, Primordial Shell Freeze-Out ($5+n^{-2}$), Hubble ($H_0$) & $S_8$ Tensions, and LISA Geometry:** Extends Lab 2's discrete-to-continuum elliptic perimeter overshoot ($e \in [0.95, 0.98]$, hitting $5.361:1$ at $e = 0.968$), models Boltzmann-weighted low-$n$ primordial shell freeze-out ($10\text{--}25\%$ $n=1$ mix $\implies 5.325\text{--}5.438:1$), derives pre-recombination plasma screening ($s_{\mathrm{CMB}} \in [1.3\%, 1.9\%]$) to resolve the $H_0$ tension ($67.40 \to 73.04\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$), applies zone-edge Bragg group-velocity damping ($k_{\mathrm{Bragg}} \in [0.38, 0.48]\ h\,\mathrm{Mpc}^{-1}$) to suppress $S_8$ ($0.832 \to 0.743$), and evaluates normalized multipole anisotropy across LISA test-mass polyhedra ($17.00\%$ cube vs.\ $4.40\%$ tetrahedron vs.\ $0.00\%$ cuboctahedron). |
| **Lab 11** | Paper XIII | Strong-Force Confinement, $C_3$ Eisenstein Phase Algebra ($\mathbb{Z}[\omega]$), $\sqrt{2}\ \mathrm{fm}$ Pion Range, Deuteron Binding, and All 7 Nuclear Magic Numbers|
| **Lab 12** | Paper XIV | **Electroweak Symmetry Breaking, Lepton Generations, PMNS Mixing & Weak Half-Lives:** Partitions the $13$ rotational axes of the $N=4$ cuboctahedron into $3$ square-face weak axes and $4$ triangular neutrino axes, verifying $\sin^2\theta_W = 3/13$, $(M_W, M_Z, M_H)$, the $v/28^2$ Koide lepton masses, muon/neutron decay half-lives, PMNS angles, and 3D polyhedral axis geometry. |
| **Lab 13** | Paper XV | **Polyhedral Quark Mass Ladder, Heavy Koide Triad, Unitary CKM Matrix & Radiative Neutron Decay:** Derives all six quark masses ($u, d, s, c, b, t$) and scans nearby polyhedral denominators, verifies $Q_K(c,b,t) = 0.6695$ above $\Lambda_{\mathrm{QCD}}$, constructs the unitary $3 \times 3$ CKM matrix with $\delta_{\mathrm{CP}} = \arccos(5/12)$ and $J_{\mathrm{CP}} = 3.09 \times 10^{-5}$, and resolves $t_{1/2}^n = 613.4\ \mathrm{s}$ ($0.74\%$). |
| **Lab 14** | Paper XVI | Scalar Higgs sector ($\lambda_H^{(0)} = 1/8$, $M_H = 125.21\ \mathrm{GeV}$, $\kappa_\lambda = 1.00568$), Stella Octangula ($T_+ \oplus T_-$) duality & interactive 3D COLLADA model (`assets/3d/Figure_1.dae`), baryogenesis ($\eta_B = 6.18 \times 10^{-10}$), 9-channel Higgs branching ratios, 17-particle mass hierarchy, and RG vacuum stability below $\Lambda_{\mathrm{cell}} = 305.1\ \mathrm{TeV}$ |


---

## Quick Start

1. **Run in Google Colab (Recommended):** Click the **Open In Colab** badge above and select **Runtime → Run all** to execute Labs 1–14 and generate all publication figures.
2. **Run Locally:**
   ```bash
   git clone https://github.com
   cd benchmarks
   pip install numpy matplotlib scipy jupyter
   jupyter notebook Pi_Relativity_Interactive_Lab.ipynb

   
## Complete Sixteen-Paper Treatise Reading Order

All Sixteen papers are published open-access in the [Zenodo Pi Relativity Community](https://zenodo.org/communities/pi-relativity):

| Paper | Title | Core Derivations & Benchmarks | Zenodo Archive |
| :--- | :--- | :--- | :--- |
| **Paper I** | *The Transcendental Arithmetic of the Cosmos* | Invariant cursor budget ($v_{\mathrm{trans}}^2 + v_{\mathrm{internal}}^2 = c^2(1 - 2\Phi_{\mathrm{shared}})$), Lorentz time dilation, and gravitational clock slowing | [`DOI:10.5281/zenodo.24122393`](https://doi.org/10.5281/zenodo.24122393) |
| **Paper II** | *The Electrodynamics of Pi Relativity* | Chiral Phase Bifurcation and the Geometric Origin of Elementary Charge | [`DOI:10.5281/zenodo.24186349`](https://doi.org/10.5281/zenodo.24186349) |
| **Paper III** | *Magnetism and the Lorentz Force in Pi Relativity* | Chiral Phase Circulation, Non-Thermal Residual Strain, and Transverse Cursor-Latency Torque | [`DOI:10.5281/zenodo.24407631`](https://doi.org/10.5281/zenodo.24407631) |
| **Paper IV** | *The Discrete Geometry of Pi Relativity* | Transcendental Remainder ε₀ = 2π − 6, Hexagonal–Simplicial Closure, and Bounded Cursor Kinematics | [`DOI:10.5281/zenodo.24573357`](https://doi.org/10.5281/zenodo.24573357) |
| **Paper V** | *The Gravitational Three-Body Problem in Pi Relativity* | Singularity-Free Simplicial Refraction, Shared Volumetric Strain Ledgers, and Bounded Multi-Body Dynamics | [`DOI:10.5281/zenodo.24573546`](https://doi.org/10.5281/zenodo.24573546) |
| **Paper VI** | *The Discrete Thermodynamics of Pi Relativity* | Countable Simplicial Microstates, Irreversible ε₀ Dispersal, and Horizon Area-Law Entropy | [`DOI:10.5281/zenodo.24632587`](https://doi.org/10.5281/zenodo.24632587) |
| **Paper VII** | *The Discrete Cosmology of Pi Relativity* | 3D $(x,y,z)$ whole-perimeter shell cloning ($1+z = k_{\mathrm{obs}}/k_{\mathrm{emit}}$), Type Ia supernova $\mu_{\Pi}(z)$ without dark energy, Hubble tension ($+8.1\%$), CMB sound horizon ($\ell_1 \approx 220$), and flat galaxy rotation curves ($a_0 = cH_0\epsilon_0/2\pi$) |[`DOI:10.5281/zenodo.24805474`](https://doi.org/10.5281/zenodo.24805474) |
| **Paper VIII** | **The Discrete Origin of the Pauli Principle in Pi Relativity:** *Chiral Knot Statistics and Spin-1/2 Emergence* | Derives $4\pi$ ($720^\circ$) spinor return, plaquette exchange antisymmetry ($e^{i\pi} = -1$), Pauli exclusion ($\lvert\Phi_{\mathrm{cell}}\rvert \le \varepsilon_0/2$), Fermi–Dirac vs. Bose–Einstein statistics, and the discrete unitary Dirac walk from binary chiral defects ($\pm\varepsilon_0/2$) on $N=4$ tetrahedral cells. |[`DOI:10.5281/zenodo.24993214`](https://doi.org/10.5281/zenodo.24993214) |
| **Paper IX** | **Atomic Shell Structure and Chiral Entanglement in Pi Relativity:** *Discrete Origin of the Periodic Table and Bell Correlations* | Derives $2n^2$ Periodic Table shells, $+4$ sub-shell steps ($4l+2$), $H_n = 5C(n)+2$ cuboctahedral sector partitioning, $Z_{\mathrm{eff}}$ strain screening, and CHSH Bell violations ($S = 2\sqrt{2}$) from $\chi_A + \chi_B = 0$ conservation without superluminal signaling. | [`DOI:10.5281/zenodo.25077071`](https://doi.org/10.5281/zenodo.25077071)|
| **Paper X** | **Light as a Zero-Chirality Tick Ripple in Pi Relativity:** *Discrete Electrodynamics, Null Proper Time, and the Double-Cover Uncertainty Floor* | Derives $c = \Delta x / \Delta t$ invariance and null proper time ($\Delta\tau = 0$) from $\chi = 0$ seam fusion ($e^{+i\pi}\cdot e^{-i\pi} = +1$), arrival-only quantum indistinguishability, transverse vacuum vs.\ longitudinal shell polarization duality, second-order discrete Maxwell Poynting flux ($\nabla_{\mathrm{disc}}\cdot\mathbf{B} = 0$), and the two-stage uncertainty bound $\Delta x\,\Delta p \ge \hbar/2 = h/(4\pi)$. | [`DOI:10.5281/zenodo.25168156`](https://doi.org/10.5281/zenodo.25168156) |
| **Paper XI** | **Polyhedral Screening Shells in Pi Relativity:** *Cuboctahedral Confinement, Refractive Media, Negative Effective Mass, Horizon Trapping, and the 5 : 1 Cosmic Matter Partition* | Derives microscopic shell screening ($s \in [0,1]$) and reversible seam absorption ($\Delta\chi=0$), proves pentagonal dodecahedral modes ($3\pm\sqrt{5}$) fail standing-wave closure until $s=1$, distinguishes linear ledger ticks from quadratic round-trip observables ($\omega^2, n^2, \psi ^2$), derives causal refractive slowdown ($n_{\mathrm{eff}} > 1$), bounded negative effective mass ($m_{\mathrm{eff}} < 0$), anisotropic inertia ($m_{\mathrm{eff},\parallel} \neq m_{\mathrm{eff},\perp}$), constant-tick horizon trapping ($v_g \to 0$), and the $5.00:1$ cosmic matter split ($H_n = 5\,C(n)+2$). | [`DOI:10.5281/zenodo.25277180`](https://doi.org/10.5281/zenodo.25277180) | 
| **Paper XII** | **Cosmological Projection in Pi Relativity:** *Discrete Elliptic Overshoot, Primordial Shell Freeze-Out ($5 + n^{-2}$), the Hubble and $S_8$ Tensions, and LISA Test-Mass Geometry* | Resolves three major cosmological discrepancies as continuum projection biases of the discrete $N=4$ cuboctahedral ledger: (i) explains Planck's $\Omega_c/\Omega_b \approx 5.36:1$ ratio via $4:1$ tidal-filament elliptic perimeter overshoot ($+7.217\%$ at $e=0.968$) and Boltzmann-suppressed primordial shell freeze-out ($5+n^{-2}$ across $n=1,2$); (ii) reconciles Planck ($67.40$) and local SH0ES ($73.04\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$) Hubble rates via pre-recombination plasma screening ($s_{\mathrm{CMB}} = 1.61\%$); (iii) resolves the $S_8$ clustering tension ($0.832 \to 0.743$) via Brillouin zone-edge Bragg damping ($k_{\mathrm{Bragg}} = 0.42\ h\,\mathrm{Mpc}^{-1}$); and (iv) demonstrates how $12$-vertex cuboctahedral isotropy eliminates the $17.00\%$ $\cos 4\theta$ corner-fringing anisotropy of cubic test masses for ESA's $2035$ LISA mission. | [`DOI:10.5281/zenodo.25371731`](https://doi.org/10.5281/zenodo.25371731) |
| **Paper XIII** | **Strong-Force Confinement in Pi Relativity:** *$C_3$ Eisenstein Phase Algebra, Hadronic Scales, and Nuclear Magic Numbers on the Discrete $N=4$ Ledger* | Extends the discrete $N = 4$ cuboctahedral ledger to Quantum Chromodynamics and nuclear structure: (i) introduces $C_3$ Eisenstein phase algebra ($\mathbb{Z}[\omega]$, $1 + \omega + \omega^2 = 0$) to prove linear flux-tube confinement ($\sigma_{\mathrm{lat}} = 2\pi\hbar c / (\sqrt{2}\,a_{\mathrm{cell}}^2) = 876.70\ \mathrm{MeV\,fm^{-1}}$) for open quark states and $\|Q\|^2 = 0$ freedom for color singlets; (ii) derives the $\sqrt{2}\,a_{\mathrm{cell}} = 1.4142\ \mathrm{fm}$ Yukawa pion range ($0.03\%$ match to $\hbar c / m_{\pi^\pm} = 1.4138\ \mathrm{fm}$), the $120^\circ$ ($e = \sqrt{3}/2$) elliptic-projected proton charge radius ($r_p^{\mathrm{proj}} = 0.8414\ \mathrm{fm}$), and $\Delta(1232)\text{--}N(939)$ hyperfine splitting ($292.87\ \mathrm{MeV}$); and (iii) reproduces forward deuteron binding ($E_B = 2.2255\ \mathrm{MeV}$) and all seven empirical nuclear magic numbers ($2, 8, 20, 28, 50, 82, 126$) from nested polyhedral closures without fitted spin-orbit parameters.|[`DOI:10.5281/zenodo.25467470`](https://doi.org/10.5281/zenodo.25467470)|
| **Paper XIV** | **Weak-Force Unification in Pi Relativity:** *Part I - Electroweak Symmetry Breaking, Lepton Generations, and Decay Half-Lives on the Discrete $N=4$ Ledger* | Derives electroweak mixing ($\sin^2\theta_W = 3/13$) and boson masses $(M_W, M_Z, M_H)$ from $C_2$ square-face transitions on the $13$-axis cuboctahedron, fixes the charged-lepton Koide scale $M_0^2 = v/28^2$, evaluates muon/neutron weak half-lives, and predicts PMNS neutrino mixing ($\sin^2\theta_{23} = 4/7$, $\sin^2\theta_{12} = 0.3049$, $\sin^2\theta_{13} = 1/45$) and normal-ordering mass splittings. | [`DOI:10.5281/zenodo.25562444`](https://doi.org/10.5281/zenodo.25562444) |
| **Paper XV** | **Weak-Force Unification in Pi Relativity:** *Part II - Quark Masses, CKM Mixing, and Polyhedral Shape Arithmetic on the Discrete $N=4$ Ledger* | Extends the $N=4$ cuboctahedral ledger and radix-6 shape grammar across all six quark flavors ($m_u$ through $m_t$), establishes the heavy-quark $(c, b, t)$ Koide triad above $\Lambda_{\mathrm{QCD}}$, derives the full $3 \times 3$ unitary CKM matrix ($\delta_{\mathrm{CP}} = \arccos(5/12)$, $J_{\mathrm{CP}} = 3.09 \times 10^{-5}$, $\sin 2\beta = 0.715$), and resolves the free-neutron $\beta$-decay half-life to $613.4\ \mathrm{s}$ ($0.74\%$). | [`DOI:10.5281/zenodo.25607473`](https://doi.org/10.5281/zenodo.25607473) |
| **Paper XVI** | *The Scalar Higgs Sector, Stella Octangula Duality, and Standard Model Unification in Pi Relativity* (Standard Model Unification, Part III — Final) | Stella Octangula ($T_+ \oplus T_-$) matter–antimatter duality & octahedral waist ($\mathcal{O}_6$), baryogenesis ($\eta_B = 6.18 \times 10^{-10}$, $1.0\%$), scalar Higgs sector ($\lambda_H^{(0)} = 1/8$, $M_H = 125.21\ \mathrm{GeV}$, $\kappa_\lambda = 1.00568$, $\Gamma_H = 4.099\ \mathrm{MeV}$, 9 decay BRs), 17-particle mass hierarchy, and RG vacuum stability below $\Lambda_{\mathrm{cell}} = 305.1\ \mathrm{TeV}$. | [`DOI:10.5281/zenodo.25731663`](https://doi.org/10.5281/zenodo.25731663)|



---

## Citation

If you reference the *Pi Relativity* treatise or software suite, please cite:

```bibtex
@misc{mcclure2026pirelativity,
  author       = {McClure, James E.},
  title        = {Pi Relativity: The Transcendental Arithmetic of the Cosmos (Papers I--XV & Interactive Benchmark Suite v2.0.0)},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24658117},
  url          = {https://zenodo.org}
}
```

---

## License

All papers and code in this repository are released under the [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org) license.
