# Projeto Ômega — Central Scientific Hub (16 Official CERN/Zenodo DOIs)

[![Live Portal](https://img.shields.io/badge/Portal-GitHub%20Pages-00e5ff.svg)](https://magnum013.github.io/omega-core/)
[![Zenodo Records](https://img.shields.io/badge/CERN%2FZenodo-16%20Official%20DOIs-blue.svg)](./catalog/INDICE_OFICIAL_ZENODO.md)
[![Registry CI](https://github.com/magnum013/omega-core/actions/workflows/ci_validate.yml/badge.svg)](https://github.com/magnum013/omega-core/actions/workflows/ci_validate.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

**Author:** Luan Borges Fernandes — *Ocean Systems Research Division / Projeto Ômega* (Guarulhos, SP, Brazil)  
**Interactive Portal:** https://magnum013.github.io/omega-core/  
**Machine-Readable Registry (Schema.org):** [`catalog/zenodo_registry.json`](./catalog/zenodo_registry.json)

---

## About Project Omega — Overview, Key Advances & Scope

**Project Omega** (*Ocean Systems Research Division*) is an independent research program proposing a **formal expansion of classical and relativistic physics** by incorporating **non-Markovian causal history** directly into the state space ($\mathcal{E} = \mathcal{M} \times \mathcal{P}_2(\mathcal{X})$).

While standard classical physics defines physical states purely by instantaneous configurations, Project Omega investigates how accumulated causal history modifies macroscopic dynamics (galactic rotation curves, horizon boundaries, covariant Schwarzschild trajectories) and **often recovers standard quantum mechanics as a formal limit** — for example, recovering Planck's constant ($\hbar_\Omega \to \hbar$) in the zero-memory limit ($K_{\mathrm{eff}} \to 1$, [DOI #8](https://doi.org/10.5281/zenodo.22728662)) and reproducing double-slit interference with exact Born-rule behavior and a vanishing Sorkin parameter ($|\kappa| = 6.22\times 10^{-15}$, [DOI #9](https://doi.org/10.5281/zenodo.22728568)).

In astrophysics, this same horizon-memory mechanism addresses the **dark matter problem** directly: by deriving the critical acceleration scale $a_0 = cH_0/(2\pi)$ from the cosmological horizon boundary rather than postulating unseen particle halos, Project Omega accounts for the flat rotation curves of **153 SPARC galaxies** ($3{,}069$ radial data points) without relying on particle dark matter halos — favored over standard NFW dark matter halos in Bayesian model selection ($\Delta\mathrm{BIC} = +223.84$ to $+976.91$ in favor of $\Omega$, [DOI #10](https://doi.org/10.5281/zenodo.22727763), [DOI #11](https://doi.org/10.5281/zenodo.22698535), [DOI #12](https://doi.org/10.5281/zenodo.23019172)).

### What Is Mathematically New?
Rather than discarding established mathematics, the program combines **Wasserstein optimal transport ($W_1 / W_2$)**, **Fisher–Rao information geometry**, and **harmonic analysis** with original discrete history structures (**AIDH unfolding algebras**, [DOI #3](https://doi.org/10.5281/zenodo.22802518), and **Modular Rotation Algebra** on divisor measures, [DOI #4](https://doi.org/10.5281/zenodo.22779943)) and their continuous non-Markovian limits. Every claim is anchored to **17 permanent CERN/Zenodo DOIs** and deterministic Python verification scripts so peers can evaluate the results directly from code and data.

### Key Verified Advances
* **Enriched State Spaces ($\mathcal{E} = \mathcal{M} \times \mathcal{P}_2(\mathcal{X})$ — [DOI #15](https://doi.org/10.5281/zenodo.24798749)):** Continuous-limit convergence ($\mathcal{O}(\Delta s)$, $\mathcal{O}(\Delta s^2)$), $8.2\times 10^5$-fold empirical separation over memoryless Markovian flows in 1D $W_2$ PDE ablation, and Bianchi-projected covariant Schwarzschild dynamics ($\|U^2+1\| \le 2.9\times 10^{-11}$).
* **Analytic Number Theory & Divisor Optimal Transport ([DOI #13](https://doi.org/10.5281/zenodo.24118584), [DOI #14](https://doi.org/10.5281/zenodo.24559951)):** Exact Benford quantization bounds, Arb ball-arithmetic certification (`python-flint`, 458 intervals) of unconditional Wintner–PNT divergence for Highly Composite Numbers, exponential $2^r$ orthogonal separation, and bi-base $(2,3)$ injectivity.
* **Astrophysics, Gravity & Quantum Limits ([DOI #10](https://doi.org/10.5281/zenodo.22727763), [DOI #11](https://doi.org/10.5281/zenodo.22698535), [DOI #12](https://doi.org/10.5281/zenodo.23019172)):** Bayesian selection across **153 SPARC galaxies** ($3{,}069$ points, $\Delta\mathrm{BIC} = +223.84$ to $+976.91$ in favor of $\Omega$), horizon-boundary derivation of $a_0 = cH_0/(2\pi)$, relational quantum clock holonomy, and zero-parameter double-slit interferometry calibrated to Zeilinger et al. (1988) cold neutrons (`0.0881%` error).
* **Open Industrial & Algorithmic Benchmarks ([DOI #6](https://doi.org/10.5281/zenodo.22729019)):** Silent Bell oscillatory diagnostics (`93.3% ± 8.2%` 5-fold CV), deterministic TSPLIB optimization (`0.5982%` GAP on `u1432`; `0.0000%` on `lin318`), and a clean-room black-box cryptographic audit harness.

### Explicit Scope, Trade-Offs & Negative Results
* **Pre-Registered Falsification ([DOI #16](https://doi.org/10.5281/zenodo.24805677), Phases I–IV):** Negative results and structural obstructions (Beurling–Nyman plateau for $b_2$, quartic moment limits, $H_{\mathrm{Otto}}$ picket-fence rigidity, and overdetermined 1D inverse-spectral falsification) are published alongside positive identities under SHA-256 pre-registration.
* **Strict Physical Demarcation ([DOI #1](https://doi.org/10.5281/zenodo.23993958)):** Effective boundary models (Harmonic Tidal Damper v3.5) obey $F=ma$, equivalence, and WEC/NEC $\ge 0$ with $F_{\mathrm{spurious}} \equiv 0.00\text{ nN}$.
* **IP & Maturity Boundaries:** Proprietary cryptographic permutation internals remain offline under a Black-Box Defense Protocol; the open harness transparently documents the **TRL 3–4 (CPython)** reference-model scope (including CPython's `IS_ZERO()` sub-200ns timing floor) prior to a constant-time C/Rust port.

---

## Modular 6-Repository Architecture (All Live)

```mermaid
flowchart TD
    HUB["omega-core<br/>Central Portal + 16-DOI Registry + GitHub Pages"]
    ESS["omega-enriched-state-spaces<br/>DOIs #3, #15, #17 · E = M x P2(X), Schwarzschild v2 & GKSL Kernel v2"]
    W2Z["omega-w2-zeta-bridge<br/>DOIs #4, #13, #14, #16 · ARM, W1/W2 & Falsification"]
    GRV["omega-gravity-and-cosmology<br/>DOIs #1, #5, #10, #11, #12 · SPARC, a0=cH0, Dirac, Clock"]
    CAU["omega-causal-foundations<br/>DOIs #7, #8, #9 · Omega-M.2, Genesis & Double-Slit"]
    IND["omega-industrial-benchmarks<br/>DOI #6 · Silent Bell, TSPLIB & Black-Box Crypto Demo"]

    HUB --> ESS
    HUB --> W2Z
    HUB --> GRV
    HUB --> CAU
    HUB --> IND
```

| Repository | Scope & Synchronized DOIs | Automated CI | License |
|---|---|---|---|
| **[`omega-core`](https://github.com/magnum013/omega-core)** | Central vitrine, Schema.org `zenodo_registry.json`, GitHub Pages portal | [![CI](https://github.com/magnum013/omega-core/actions/workflows/ci_validate.yml/badge.svg)](https://github.com/magnum013/omega-core/actions) | `CC-BY-4.0` |
| **[`omega-enriched-state-spaces`](https://github.com/magnum013/omega-enriched-state-spaces)** | DOIs **#3**, **#15**, **#17** — $\mathcal{E}=\mathcal{M}\times\mathcal{P}_2(\mathcal{X})$, $W_2$ ablation ($8.2\times 10^5\times$), Schwarzschild v2, GKSL Quantum Kernel v2 | [![CI](https://github.com/magnum013/omega-enriched-state-spaces/actions/workflows/ci_audit.yml/badge.svg)](https://github.com/magnum013/omega-enriched-state-spaces/actions) | `CC-BY-NC-ND-4.0` |
| **[`omega-w2-zeta-bridge`](https://github.com/magnum013/omega-w2-zeta-bridge)** | DOIs **#4**, **#13**, **#14**, **#16** — ARM, Arb-certified Wintner–PNT, orthogonal separation, pre-registered falsification | [![CI](https://github.com/magnum013/omega-w2-zeta-bridge/actions/workflows/ci_audit.yml/badge.svg)](https://github.com/magnum013/omega-w2-zeta-bridge/actions) | `CC-BY-4.0` |
| **[`omega-gravity-and-cosmology`](https://github.com/magnum013/omega-gravity-and-cosmology)** | DOIs **#1**, **#5**, **#10**, **#11**, **#12** — SPARC 153 galaxies, $a_0=cH_0$, 3+1 ADM Dirac, Quantum Clock, Inertial Mask v3.5 | [![CI](https://github.com/magnum013/omega-gravity-and-cosmology/actions/workflows/ci_audit.yml/badge.svg)](https://github.com/magnum013/omega-gravity-and-cosmology/actions) | `CC-BY-4.0` |
| **[`omega-causal-foundations`](https://github.com/magnum013/omega-causal-foundations)** | DOIs **#7**, **#8**, **#9** — $\Omega$-M.2, Dimensional Genesis, Double-Slit Bridge Operator (Zeilinger 1988, Born/Sorkin exact) | [![CI](https://github.com/magnum013/omega-causal-foundations/actions/workflows/ci_audit.yml/badge.svg)](https://github.com/magnum013/omega-causal-foundations/actions) | `CC-BY-4.0` |
| **[`omega-industrial-benchmarks`](https://github.com/magnum013/omega-industrial-benchmarks)** | DOI **#6** — Silent Bell (`93.3% ± 8.2%` CV), clean-room TSPLIB Fênix, black-box crypto audit harness | [![CI](https://github.com/magnum013/omega-industrial-benchmarks/actions/workflows/ci_audit.yml/badge.svg)](https://github.com/magnum013/omega-industrial-benchmarks/actions) | `CC-BY-4.0` |

---

## Complete 16-DOI CERN/Zenodo Catalog

See [`catalog/INDICE_OFICIAL_ZENODO.md`](./catalog/INDICE_OFICIAL_ZENODO.md) for the full bibliographic index and [`catalog/zenodo_registry.json`](./catalog/zenodo_registry.json) for machine-readable Schema.org metadata.

### Verify Registry Integrity Locally

```bash
python catalog/validate_registry.py
```
