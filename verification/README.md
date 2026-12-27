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

## Independent dark-count checks

The standard-library tests run inside the main command or separately with

```sh
python verification/dark_counts.py
```

- For four photons, sum the identity, four edge swaps, two perfect matchings and the signed cycles over the event that all clicks lie in a specified detector subset. Invert these containment probabilities using exact rational arithmetic. At eight detectors the test compares every one of the 256 support probabilities and derivatives against independent forward propagation of surviving photon occupations followed by independent dark bits.
- With sixteen detectors, the zero-overlap reference recovers information $`87/56`$ in all supports and $`693/512`$ from four clicks alone with no noise. For $`r=1/4`$, $`\eta=3/4`$, $`d=1/16`$, these become approximately $`0.07375746`$ and $`0.05896374`$. At this size other support counts still contribute.
- At $`m=n^2`$, $`1-\eta=1/n`$ and $`d=1/n^2`$, a recurrence adds photons one at a time and then sums the binomial probabilities of exactly filling each deficit. The [reference count weight](../science/dark-counts.md#what-survives-conditioning-on-a-click-set) $`2p_0^2/p_n`$ is about $`0.051911`$ at $`n=1024`$, near the limiting $`0.051861`$. The test rejects the clean-history shortcut $`2p_0`$. This recurrence checks the weight in the limit formula. The finite full Fisher information also depends on the identities of the clicked ports.
- Direct maximization of the limiting information checks the predicted useful widths with and without loss. A separate phase check tests the effect of one indistinguishable spurious label, including ties. A two-point distribution shows how the contradiction would fail if only the first phase moment vanished.

The [noise threshold and equal-fanout limit](../science/dark-counts.md) follow from the analytical argument. The tests examine its finite ingredients and consequences.
