# Reproduce the finite checks

Run from the repository root in a Python 3.12 environment.

```sh
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/run_all.py --output /tmp/photonic-cycle-checks.json
```

The verifier builds the spatial density matrices directly from the internal Gram matrices and compares them with the independent sum over cycle matchings and oriented permutations. It checks the smallest baseline eigenvalue, the inverse-trace bounds, the spatial Fisher information bounds and loss blindness for every proper input subset for four to six photons. For four and five photons it also propagates the first-quantized spatial states through a discrete Fourier multiport and checks both the modular law and the full occupation record's Fisher information. These are finite checks of the analytic formulas and inequalities.
