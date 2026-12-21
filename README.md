# ReSTB: Real-space Symmetry-constrained Tight-Binding

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Affiliation: HKUST](https://img.shields.io/badge/Affiliation-HKUST_Physics-orange.svg)](https://physics.ust.hk/)

**ReSTB** (Real-space Symmetry-constrained Tight-Binding) is an open-source computational framework for studying magnetic and non-magnetic materials. It systematically derives the full-symmetry Hamiltonian in real space under periodic boundary conditions (PBC) without relying on Computer Algebra Systems (CAS).

## Installation

At the project root directory, run:

```bash
pip install -e .
```

## Quick Start & Workflow

1. Navigate to an example working directory:
   ```bash
   cd examples/XXX/
   ```
2. Initialize the crystal structure and symmetry matrices from a `.cif` file:
   ```bash
   restb-init-conf-from-cif YYY.cif
   ```
3. Fill in `conf.YYY.conf` (specify `dim`, `directions_to_study`, `truncation_radius`, and active orbitals) and `BZ_path.conf`.
4. Construct the symmetrized Hamiltonian:
   ```bash
   restb-general conf.YYY.conf
   ```
5. Fill in the numerical parameter values in `hopping_parameters.txt`.
6. Perform parallel numerical diagonalization along the high-symmetry k-path:
   ```bash
   restb-run-diag
   ```
7. Plot the electronic band structure:
   ```bash
   restb-run-plot-band --ymin=value1 --ymax=value2
   ```

## Authors & Copyright

**ReSTB** is developed and maintained by the research group of Prof. Junwei Liu at the **Department of Physics, Hong Kong University of Science and Technology (HKUST), Hong Kong SAR, China**:

* **Xi Liu** *(Department of Physics, HKUST)* [![ORCID](https://img.shields.io/badge/ORCID-0000--0001--5518--0246-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0001-5518-0246)
* **Xianqi Song** *(Department of Physics, HKUST)* [![ORCID](https://img.shields.io/badge/ORCID-0000--0002--4758--5865-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-4758-5865)
* **Xizhi Fu** *(Department of Physics, HKUST)* [![ORCID](https://img.shields.io/badge/ORCID-0009--0002--9348--7745-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0002-9348-7745)
* **Junwei Liu** *(Corresponding Author, Department of Physics, HKUST, `liuj@ust.hk`)* [![ORCID](https://img.shields.io/badge/ORCID-0000--0001--8051--7349-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0001-8051-7349)

## License

Copyright (C) 2026 Xi Liu, Xianqi Song, Xizhi Fu, and Junwei Liu (Department of Physics, Hong Kong University of Science and Technology, HKUST).

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)** - see the [LICENSE](LICENSE) file for details.

**Commercial Licensing:** 
If you wish to use ReSTB as part of a proprietary/closed-source software product or commercial cloud service without the copyleft obligations of the AGPLv3, please contact Prof. Junwei Liu (`liuj@ust.hk`) at the Hong Kong University of Science and Technology (HKUST) for a commercial license.