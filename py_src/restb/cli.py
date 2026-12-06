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