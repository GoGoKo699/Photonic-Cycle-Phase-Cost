# Photonic Cycle Phase Cost

**How many prepared photon batches does it take to read a phase that only the complete overlap cycle can reveal?** Consider $`n`$ single photons, one per input port, with adjacent internal-state overlap amplitude $`r`$ and zero overlap between nonneighbors. The two sources have phases $`0`$ and $`\pi`$ around the cycle. The apparatus reads spatial modes. Each photon is independently transmitted with probability $`\eta`$, and every preparation is charged.

| Regime | Result |
| --- | --- |
| $`nr^4=O(1)`$ | Fourier counting and optimal reduced-spatial measurements both use $`\Theta((\eta^n r^{2n})^{-1})`$ batches at fixed error. |
| $`nr^4\to a\lt \infty`$ | The full Fourier counts and their modular residue retain the same fraction $`e^{-a}`$ of the available spatial information. |
| Weak overlap and $`M/n^2\to\alpha\in(0,\infty)`$ | Equal Fourier fanout retains the optimal fraction $`e^{-1/(2\alpha)}`$ of the full Fourier Fisher information with ideal threshold detectors. |
| Independent dark probability $`d`$ per detector, $`nr^4=O(1)`$ | A static passive threshold receiver can retain nonvanishing information per batch exactly when $`M=\Omega(n^2)`$, $`d=O(n^{-2})`$ and $`1-\eta=O(n^{-1})`$. |
| Fixed $`0\lt r\lt 1/2`$ | Optimal spatial information grows exponentially in $`n`$ with a computable rate $`\gamma(r)\gt 0`$. Full Fourier counts yield only a bounded improvement over the modular statistic. |
| Flat-amplitude passive networks | Even with full counts and adaptive settings, the optimum fixed-error order is $`\Theta((\eta r^2)^{-n})`$. |

Losing any photon removes the phase dependence. On a surviving preparation, apply the $`n`$-mode Fourier transform and compute the sum of the detected output indices modulo $`n`$. Its cosine is an explicit scored measurement. The sharp comparison comes from the information of the entire reduced spatial state, which gives the improved fixed-overlap budget $`\Theta((\eta r^2 e^{\gamma(r)})^{-n})`$. Finite path calculations give upper and lower bounds on $`\gamma(r)`$ with interval width decreasing as the inverse path length.

**When should some detectors stay off?** Extra ports reduce collisions and create more opportunities for false clicks. A false click can disguise a lost photon. For example, take $`n^2`$ available detectors, dark probability $`1/n^2`$ per detector, loss probability $`1/n`$ per photon and vanishing overlap. Equal Fourier splitting across all detectors gives limiting Fisher information $`0.051861`$ about the signed cycle coefficient per preparation. Using only about $`54.4\%`$ of them raises it to $`0.072477`$. The [dark-count analysis](science/dark-counts.md) gives the optimal width for equal splitting. At positive dark intensity the best constant across arbitrary passive designs remains open.

## Read the science

- [Model, exact spatial states and loss](science/model.md)
- [Inverse-trace proof and fixed-overlap exponent](science/spatial-information.md)
- [Fourier count laws and flat-amplitude converse](science/fourier-readout.md)
- [Sharp threshold-detector limit and equal fanout](science/threshold-readout.md)
- [False clicks, useful fanout and the noise threshold for arbitrary passive networks](science/dark-counts.md)
- [Shot costs and limiting error curve](science/sampling-cost.md)
- [Related work and attribution](references/RELATED_WORK.md)

The arbitrary spatial comparison concerns the reduced state of each preparation. The optical model operates within each preparation and excludes coherent mixing of raw photons across batches. At fixed nonzero overlap, the optimal shot cost for general non-flat passive networks remains open.

## Sister project

[NOON Threshold Readout](https://github.com/GoGoKo699/NOON-Threshold-Readout) studies the sign of a two-branch optical cat using the same passive threshold hardware. With ideal detectors, one-arm fanout attains the NOON total-variation limit and equal fanout attains the cycle Fisher-information limit. Independent dark counts impose the same detector noise scale in the two models. [Cycle and NOON comparison](https://github.com/GoGoKo699/NOON-Threshold-Readout/blob/main/science/cycle-comparison.md)

## Learn the project

The [educational bridge](learning/ANCHOR.md) follows Kotowski et al., *Characterizing Photonic Partial Distinguishability Through Gram Matrix Tomography*. The [30 milestones](learning/MILESTONES.md) connect partial distinguishability, cyclic phase measurements and statistical testing to the inverse-trace, count-law, and threshold proofs. The [reading guide](llms.txt) maps questions to the authoritative accounts.

## Reproduce the finite checks

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The [verification notes](verification/README.md) describe the independent Gram and matching constructions, the loss-sector checks, the full occupation calculations, six threshold cases covering unequal fanout and loss, and tests of dark-count contamination by two independent enumerations.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
