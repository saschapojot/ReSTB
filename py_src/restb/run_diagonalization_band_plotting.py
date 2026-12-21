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
import sympy as sp

from restb.plot_energy_band.block_diagonalization import subroutine_eigen_problem_for_energy_band_plot


def main():
    sp.init_printing(use_unicode=False, wrap_line=False)

    # Set up the argument parser
    parser = argparse.ArgumentParser(
        description="Run diagonalization for plotting energy bands."
    )

    # Required positional argument
    # parser.add_argument(
    #     "confFileName",
    #     type=str,
    #     help="Path to the input .conf file (e.g., /path/to/mc.conf)"
    # )

    # Optional arguments to replace the hardcoded values
    parser.add_argument(
        "-p", "--num_processes",
        type=int,
        default=12,
        help="Number of processes to use (default: 12)"
    )

    parser.add_argument(
        "-n", "--interpolate_point_num",
        type=int,
        default=200,
        help="Number of interpolation points (default: 200)"
    )

    parser.add_argument(
        "-q", "--quiet",
        action="store_false",
        dest="verbose",
        help="Disable verbose output (default is verbose=True)"
    )

    # Parse the arguments passed from the CLI
    args = parser.parse_args()

    # Run the diagonalization subroutine using the parsed arguments
    out_pickle_file_name = subroutine_eigen_problem_for_energy_band_plot(
        args.num_processes,
        args.interpolate_point_num,
        args.verbose
    )

    print(f"out_pickle_file_name={out_pickle_file_name}")

# This ensures the script can still be run directly using `python run_diagonalization_band_plotting.py ...`
if __name__ == "__main__":
    main()