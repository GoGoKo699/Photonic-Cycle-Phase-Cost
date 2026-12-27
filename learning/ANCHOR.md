# Educational anchor and bridge

Marcin Kotowski, Marco Robbio, Oliver Reardon-Smith, Benoit Seron, Leonardo Novo, Ernesto F. Galvão and Michał Oszmaniec, *Characterizing Photonic Partial Distinguishability Through Gram Matrix Tomography*, arXiv:2610.06736v1, 5 October 2026. The passages below build the measurement model from one photon per port and develop the Fourier measurement used in this project. [Preprint and version history](https://arxiv.org/abs/2610.06736v1)

## Read the source

| Passage | What to look for | Project route |
|---|---|---|
| §II, pp. 3–4, Eqs. (5) and (7) | An internal state travels with each input mode. Tracing out the internal factors leaves a density matrix indexed by spatial permutations. A passive network acts on each spatial factor before detection. | [Physical model and spatial state](../science/model.md) |
| §II and §III A, pp. 4–5, Eq. (10) | With pure product internal inputs, each spatial matrix entry is a product of Gram entries. Closed permutation cycles give products invariant under a rephasing of the individual source vectors. | [Cycle-supported overlap model](../science/model.md) |
| §III C, pp. 6–8 | A spanning tree can carry the phase convention. The extra edges close cycles and supply the remaining phase data. For a ring with no chords there is a single such phase, on the entire ring. | [Phase promise](../science/model.md) |
| §IV(a), pp. 9–10, Eqs. (46)–(47) | The Fourier multiport diagonalizes the cyclic shift. The weighted sum of the output occupations gives the associated eigenphase. | [Physical Fourier receiver](../science/fourier-readout.md) and [threshold fanout](../science/threshold-readout.md) |

The terminology and section numbers follow the [v1 PDF](https://arxiv.org/pdf/2610.06736v1).

## Translate the model

| Anchor | Here | Role |
|---|---|---|
| Internal states $`\rho_j`$ and Gram entries $`G_{jk}`$ for pure inputs | $`\rho_j=\vert\psi_j\rangle\langle\psi_j\vert`$ and $`G_{jk}=\langle\psi_j\vert\psi_k\rangle`$ | One independently prepared pure photon in each of $`n`$ distinct inputs |
| External state $`\Omega_{\mathrm{ext}}(\rho)`$ | Spatial density matrix $`(A\pm r^nB)/n!`$ on the permutation sector for a complete batch | $`A`$ contains the identity and disjoint neighbor swaps. $`B`$ is the sum of the two orientations of the ring shift. |
| Cyclic invariant $`\mathrm{Tr}(\rho_1\cdots\rho_n)`$ | Signed full-loop product $`\pm r^n`$ | The two hypotheses agree on overlap magnitudes and on every proper subset. |
| Occupation phases using ports numbered from one | Residue $`K=\sum_{j=0}^{n-1} j m_j\pmod n`$ on zero-based output ports | Each detected photon contributes its port index. The real part of the shift eigenphase is $`\cos(2\pi K/n)`$. |

## Work a four-port example

Use four photons and set the adjacent overlap amplitude to $`r=1/4`$. Compare loop phases $`0`$ and $`\pi`$. The two opposite pairs have zero overlap. A proper subset of the ring supports only paths and isolated sites, so its Gram phases can be removed by rephasing the individual source vectors. When all four photons survive, the two hypotheses differ through the orientation terms of the cycle.

Measure the full output occupation after a four-port Fourier interferometer. Reduce each count pattern to $`K`$. Its scores for $`K=0,1,2,3`$ are $`1,0,-1,0`$. The positive phase hypothesis raises the probability of $`K=0`$ from $`1/4`$ to $`1/4+1/512`$ and lowers the probability of $`K=2`$ to $`1/4-1/512`$. The other hypothesis reverses the two shifts. Thus the complete-batch mean score is $`\pm1/256`$. With per-photon transmissivity $`\eta`$, complete batches appear with probability $`\eta^4`$. Assigning a score of zero to every other preparation gives mean $`\pm\eta^4/256`$ per prepared batch. [Derivation and test](../science/sampling-cost.md)

Now split each Fourier output equally across two detectors. In the weak-overlap limit at four photons, compare the exact threshold information $`17/14`$ from eight detectors to the contribution $`0.890625`$ from four-click records. Records with fewer clicks can help at this size. With ideal detectors at growing $`n`$ and detector count proportional to $`n^2`$, the no-collision fraction determines the entire leading information of equal fanout. [Finite verification](../verification/README.md)

Now allow independent dark clicks. Split each of the four Fourier outputs into four children. Consider a record with one click under each parent. It can arise from one photon in each of four distinct children. It can also arise when three photons reach distinct parents and a dark click fills the gap at the fourth. The latter history contributes probability but has zero derivative with respect to the cycle coefficient. The detector supplies the same record either way, so add the probabilities and derivatives of the histories before forming the likelihood score.

At $`r=1/4`$, $`\eta=3/4`$ and dark probability $`1/16`$ per detector, summing over all four-click sets gives information $`0.058964`$ per preparation, while the entire record gives $`0.073757`$. The [finite checks](../verification/README.md#independent-dark-count-checks) compute these numbers. In the growing cycle, track how the probability of exactly compensating the deficit enters the [noisy readout formula](../science/dark-counts.md). The source's occupation phases give the starting point for this calculation.

## Cross from the measurement to the resource law

The anchor develops general Gram-matrix reconstruction and gives a Fourier procedure for measuring cyclic invariants. This project fixes a sparse ring and asks how precisely its two phases can be distinguished for a given number of preparations. The Fourier score gives an achievable cost. To establish the lower bound, one must control the likelihood ratios for **every** spatial measurement, which requires the spectrum of the phase-independent matching operator and its normalized inverse trace.

The [spatial information proof](../science/spatial-information.md) obtains that control from path recursions and the cycle closure. The [Fourier readout proof](../science/fourier-readout.md) then compares the residue and full photon-count records with the common eigenbasis of the spatial states. The [threshold proof](../science/threshold-readout.md) asks how much of that same Fourier information is accessible when each detector reports occupancy only. For the converse, follow how independent input labels reveal the phase score, then see how column orthogonality constrains the information left after collisions. With false clicks, see why [the general noise bound](../science/dark-counts.md#why-any-passive-design-needs-the-dark-count-bound) also needs the second moment of the detector phases. The [sampling proof](../science/sampling-cost.md) converts each information coefficient to a prepared-batch cost, with the loss factor and the local error limit. These are the project-specific steps to read after the source's measurement construction.

Use the [30 milestones](MILESTONES.md) to connect these derivations in order. [Scientific reading map](../science/README.md)
