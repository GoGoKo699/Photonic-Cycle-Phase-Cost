# Photonic Cycle Phase Cost

**How many prepared photon batches does it take to read a phase that only the complete overlap cycle can reveal?** Consider $`n`$ single photons, one per input port, with adjacent internal-state overlap amplitude $`r`$ and zero overlap between nonneighbors. The two sources have phases $`0`$ and $`\pi`$ around the cycle. The apparatus reads spatial modes. Each photon is independently transmitted with probability $`\eta`$, and every preparation is charged.

| Regime | Result |
| --- | --- |
| $`nr^4=O(1)`$ | Fourier counting and optimal reduced-spatial measurements both use $`\Theta((\eta^n r^{2n})^{-1})`$ batches at fixed error. |
| $`nr^4\to a\lt \infty`$ | The full Fourier counts and their modular residue retain the same fraction $`e^{-a}`$ of the available spatial information. |
| Fixed $`0\lt r\lt 1/2`$ | Optimal spatial information grows exponentially in $`n`$ with a computable rate $`\gamma(r)\gt 0`$. Full Fourier counts yield only a bounded improvement over the modular statistic. |
| Flat-amplitude passive networks | Even with full counts and adaptive settings, the optimum fixed-error order is $`\Theta((\eta r^2)^{-n})`$. |

Losing any photon removes the phase dependence. On a surviving preparation, apply the $`n`$-mode Fourier transform and compute the sum of the detected output indices modulo $`n`$. Its cosine is an explicit scored measurement. The sharp comparison comes from the information of the entire reduced spatial state, which gives the improved fixed-overlap budget $`\Theta((\eta r^2 e^{\gamma(r)})^{-n})`$. A pinned set of finite path matrices gives upper and lower bounds on $`\gamma(r)`$ with interval width decreasing as the inverse path length.

## Read the science

- [Model, exact spatial states and loss](science/model.md)
- [Inverse-trace proof and fixed-overlap exponent](science/spatial-information.md)
- [Fourier count laws and flat-amplitude converse](science/fourier-readout.md)
- [Shot costs and limiting error curve](science/sampling-cost.md)
- [Related work and attribution](references/RELATED_WORK.md)

The arbitrary spatial comparison concerns the reduced state of each preparation. The optical model operates within each preparation and excludes coherent mixing of raw photons across batches. The optimal shot cost for general non-flat passive networks remains open.

## Learn the project

The [educational bridge](learning/ANCHOR.md) follows Kotowski et al., *Characterizing Photonic Partial Distinguishability Through Gram-Matrix Tomography*. The [30 milestones](learning/MILESTONES.md) connect partial distinguishability, cyclic phase measurements and statistical testing to the inverse-trace and count-law proofs. The [reading guide](llms.txt) maps questions to the authoritative accounts.

## Reproduce the finite checks

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The [verification notes](verification/README.md) describe the independent Gram and matching constructions, the loss-sector checks, and the full occupation calculations for small instances.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
