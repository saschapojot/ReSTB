

pip install -e .

1. cd examples/XXX/
2. restb-init-conf-from-cif YYY.cif
3. fill in conf.YYY.conf
4. restb-general conf.YYY.conf
5. fill in hopping_parameters.txt
6. restb-run-diag 
7. restb-run-plot-band --ymin=value1 --ymax=value2