# Projeto Ômega — Central Scientific Hub (16 Official CERN/Zenodo DOIs)

[![Live Portal](https://img.shields.io/badge/Portal-GitHub%20Pages-00e5ff.svg)](https://magnum013.github.io/omega-core/)
[![Zenodo Records](https://img.shields.io/badge/CERN%2FZenodo-16%20Official%20DOIs-blue.svg)](./catalog/INDICE_OFICIAL_ZENODO.md)
[![Registry CI](https://github.com/magnum013/omega-core/actions/workflows/ci_validate.yml/badge.svg)](https://github.com/magnum013/omega-core/actions/workflows/ci_validate.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

**Author:** Luan Borges Fernandes — *Ocean Systems Research Division / Projeto Ômega* (Guarulhos, SP, Brazil)  
**Interactive Portal:** https://magnum013.github.io/omega-core/  
**Machine-Readable Registry (Schema.org):** [`catalog/zenodo_registry.json`](./catalog/zenodo_registry.json)

---

## Canonical 6-Repository Architecture (All Live)

```mermaid
flowchart TD
    HUB["omega-core<br/>Central Portal + 16-DOI Registry + GitHub Pages"]
    ESS["omega-enriched-state-spaces<br/>DOIs #3, #15 · E = M x P2(X) & Schwarzschild v2"]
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
| **[`omega-enriched-state-spaces`](https://github.com/magnum013/omega-enriched-state-spaces)** | DOIs **#3**, **#15** — $\mathcal{E}=\mathcal{M}\times\mathcal{P}_2(\mathcal{X})$, $W_2$ ablation ($8.2\times 10^5\times$), Schwarzschild v2 | [![CI](https://github.com/magnum013/omega-enriched-state-spaces/actions/workflows/ci_audit.yml/badge.svg)](https://github.com/magnum013/omega-enriched-state-spaces/actions) | `CC-BY-NC-ND-4.0` |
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
