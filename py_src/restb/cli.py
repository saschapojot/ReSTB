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

from restb.init_from_cif import main as init_main
from restb.general_script import main as general_main
from restb.run_diagonalization_band_plotting import main as diagonalization_main
from restb.run_plot_band import main as plot_band_main
from restb.run_2d_plot_trees import main as plot_2d_tree_main
from restb.all_trees_same_color import main as all_trees_main

def run_init_from_cif():
    """This function is triggered by the 'mstb-init-from-cif' command."""
    init_main()

def run_general():
    general_main()

def run_diagonalization():
    """This function is triggered by the band plotting command."""
    diagonalization_main()

def run_plot_band():
    """This function is triggered by the plot band command."""
    plot_band_main()


def run_2d_plot_trees():
    """This function is triggered by the plot trees for 2d command"""
    plot_2d_tree_main()