#  ReSTB: A Real-space Symmetry-constrained Tight-Binding computational framework
#  for magnetic and non-magnetic materials
#
#  Copyright (C) 2026 The ReSTB Developers:
#    - Xi Liu      (https://orcid.org/0000-0001-5518-0246)
#    - Xianqi Song (https://orcid.org/0000-0002-4758-5865)
#    - Xizhi Fu    (https://orcid.org/0009-0002-9348-7745)
#    - Junwei Liu  (https://orcid.org/0000-0001-8051-7349) <liuj@ust.hk>
#  Department of Physics, Hong Kong University of Science and Technology (HKUST)
#
#  This program is free software: you can redistribute it and/or modify
#  it under the terms of the GNU Affero General Public License as published
#  by the Free Software Foundation, version 3 of the License.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#  GNU Affero General Public License for more details.
#
#  You should have received a copy of the GNU Affero General Public License
#  along with this program. If not, see <https://www.gnu.org/licenses/>.

import argparse
import os
import sys

from restb.parse_files.parse_cif import (
    subroutine_generate_conf_file,
    subroutine_generate_all_symmetry_transformation_matrices
)

def init_configuration(cif_file_name, tol=1e-3):
    """Core logic to process the CIF file."""
    if not os.path.exists(cif_file_name):
        print(f"Error: file not found: {cif_file_name}", file=sys.stderr)
        sys.exit(4)

    print(f"Processing CIF file: {cif_file_name}")

    # Call the functions directly instead of using subprocess
    subroutine_generate_conf_file(cif_file_name, tol)
    subroutine_generate_all_symmetry_transformation_matrices(cif_file_name)

    print("Initialization complete.")


def main():
    """CLI Entry point for tb-init"""
    parser = argparse.ArgumentParser(
        description="Parse a .cif file and generate a .conf file and symmetry matrices."
    )

    # Positional argument for the file
    parser.add_argument(
        "cif_file",
        type=str,
        help="Path to the input .cif file"
    )

    # Optional argument for tolerance
    parser.add_argument(
        "--tol",
        type=float,
        default=1e-3,
        help="Numerical tolerance for parsing (default: 1e-3)"
    )

    args = parser.parse_args()

    # Execute the logic
    init_configuration(args.cif_file, args.tol)



if __name__ == "__main__":
    main()