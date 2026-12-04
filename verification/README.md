# Reproduce the finite checks

Run from the repository root in a Python 3.12 environment.

```sh
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/run_all.py --output /tmp/photonic-cycle-checks.json
```

The verifier builds the spatial density matrices directly from the internal Gram matrices and compares them with the independent sum over cycle matchings and oriented permutations. It checks the smallest baseline eigenvalue, the inverse-trace bounds, the spatial Fisher information bounds and loss blindness for every proper input subset for four to six photons. For four and five photons it also propagates the first-quantized spatial states through a discrete Fourier multiport and checks both the modular law and the full occupation record's Fisher information. The threshold section enumerates complete photon occupations and click supports for equal and unequal Fourier fanout. Six cases check the number-resolving benchmark and Fisher data processing, loss dilution, and the exact all-click contribution from intact arrivals. Two unequal allocations can differ at the same detector count. The arbitrary-network limit follows from the analytic [threshold proof](../science/threshold-readout.md).

The threshold checks can run separately with Python's standard library.

```sh
python verification/threshold_readout.py --json
```
