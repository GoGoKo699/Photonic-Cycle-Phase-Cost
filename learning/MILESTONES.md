# Project understanding map

The 30 milestones are common to all readers. The 12 background milestones connect the physical batch, the graph of overlaps, and the statistical comparison. The 18 result milestones develop the spatial converse, Fourier and threshold readout, and the cost of imperfect detectors.

Read the [educational anchor and worked example](ANCHOR.md) alongside this map. Milestone targets point to the [scientific account](../science/README.md) for complete statements and derivations.

## Background and preliminaries

### M01 Prepared photons and batches

**Question.** What is repeated in this experiment?

**Understanding target.** Describe a batch as one separately prepared photon in each of n distinct input ports. Each carries its own internal vector. The unknown hypothesis is held fixed across batches, and each batch uses fresh photons.

**Dependencies and connection.** Start here. The batch fixes the unit in which sample cost is reported. [Model](../science/model.md)

### M02 Spatial and internal degrees of freedom

**Question.** Which parts of a photon can the receiver manipulate or detect?

**Understanding target.** Distinguish port labels from polarization, frequency or other internal labels. Describe the input network as acting on the spatial coordinates and the detectors as counting photons by output port without resolving their internal labels.

**Dependencies and connection.** M01. Tracing over the internal coordinates gives the directly relevant state. [Model](../science/model.md)

### M03 Overlap amplitudes and a physical Gram matrix

**Question.** What does one Gram entry say about a pair of photons?

**Understanding target.** Read a unit diagonal as normalization and a complex off-diagonal entry as an overlap amplitude. Recall that a positive semidefinite matrix with unit diagonal is realized by unit vectors. Squaring the amplitude gives a pair overlap probability.

**Dependencies and connection.** M01–M02. The phase promise must first define two physically possible ensembles. [Model](../science/model.md)

### M04 Rephasing the individual sources

**Question.** Which phases of the Gram matrix amount to a choice of state-vector convention?

**Understanding target.** Track the change in an edge phase when its endpoints are rephased. Explain why these changes cancel in the product around a closed loop, and why a path allows all of its edge phases to be removed.

**Dependencies and connection.** M03. Local graph structure determines which phases can enter any observable. [Model](../science/model.md)

### M05 Permutation products in the spatial state

**Question.** Where do the Gram entries appear after the internal labels are traced out?

**Understanding target.** Relate two spatial permutations by a permutation of the input labels. Follow its cycles through the Gram factors of one density-matrix entry. In particular, a transposition contributes the squared magnitude of one overlap.

**Dependencies and connection.** M02–M04. This translates the graph into an operator on the permutation sector. [Model](../science/model.md)

### M06 The cyclic shift as a spatial observable

**Question.** How can a phase around the input ring be represented on the ports?

**Understanding target.** Apply one cyclic rotation to every spatial port label and identify the resulting generator. Compare the rotation and its inverse, and relate their expectations to the two orientations of the same cycle product.

**Dependencies and connection.** M05. The full loop labels a specific spatial observable. [Model](../science/model.md)

### M07 Fourier modes and the count residue

**Question.** How do number detectors read a cyclic eigenphase?

**Understanding target.** Diagonalize the one-port shift by the Fourier modes, then multiply the mode eigenphases for every detected photon. The total shift eigenphase is the weighted output occupation sum modulo the number of ports.

**Dependencies and connection.** M06. Because the weight is a sum over occupations, the measurement needs only a passive network and port counts. [Fourier readout](../science/fourier-readout.md)

### M08 Complete records and coarse graining

**Question.** What is discarded when the count pattern is replaced by its residue?

**Understanding target.** Different occupation patterns can share a residue or the same click support. Explain why exactly n distinct clicks from ideal detectors determine the residue. Give two histories with that same click record once a spurious click is possible.

**Dependencies and connection.** M02, M07. The measurement determines which information benchmark applies. [Fourier readout](../science/fourier-readout.md) · [Threshold readout](../science/threshold-readout.md)

### M09 Weak signal and the likelihood score

**Question.** Why does the noise scale matter as much as the signal?

**Understanding target.** For probabilities perturbed from a common baseline, write the first-order score as the probability derivative divided by the baseline probability. Its baseline mean square is the Fisher coefficient for that perturbation.

**Dependencies and connection.** M08. A rare baseline outcome can carry substantial information even when the absolute perturbation is small. [Sampling cost](../science/sampling-cost.md)

### M10 Commuting hypotheses and an optimal record

**Question.** When can a quantum binary experiment be reduced to a classical one?

**Understanding target.** Explain why measuring in a common eigenbasis of two commuting density matrices retains the complete likelihood information. Any further spatial measurement can then be viewed as a randomized processing of that classical outcome.

**Dependencies and connection.** M05, M09. A spatial converse can be proved by studying this sufficient record. [Spatial information](../science/spatial-information.md)

### M11 Uniform loss and the charged trial

**Question.** How does loss modify the data available per preparation?

**Understanding target.** Move identical input-independent attenuation in front of a passive network and group records by surviving photon number. The probability of retaining every photon is the single-photon transmissivity raised to the batch size.

**Dependencies and connection.** M01–M02, M08. This identifies the retention probability. Distinguish physical survival from the evidence a noisy detector supplies for it. [Model](../science/model.md)

### M12 The complete binary question

**Question.** Which resource comparison is to be proved?

**Understanding target.** State the fixed-error phase discrimination task with equal priors, internal-blind access, a full n-port batch, and known common overlap and transmissivity. Identify the difference between independent reduced spatial copies and coherently mixing raw photons across batches.

**Dependencies and connection.** M01–M11. This collects the physical and statistical prerequisites into the precise comparison. [Model](../science/model.md)

## Results and interpretation

### M13 A physical sparse ring

**Question.** Can equal adjacent overlaps sustain either loop phase?

**Understanding target.** Show that each row has two off-diagonal magnitudes r, so diagonal dominance ensures positivity for 0<r<1/2. Explain why fixing the sign of one edge changes the loop phase while preserving every magnitude.

**Dependencies and connection.** M03–M04, M12. This constructs both hypotheses inside the same physical model. [Model](../science/model.md)

### M14 Matchings and the first phase-sensitive term

**Question.** Which permutations survive the zeros of the ring Gram matrix?

**Understanding target.** Decompose allowed permutations into fixed points, disjoint nearest-neighbor swaps, and the two full-ring rotations. Separate the phase-averaged matching operator from the signed rotation term, whose amplitude is r to the power n.

**Dependencies and connection.** M05–M06, M13. The model isolates the only operator that carries the unknown sign. [Model](../science/model.md)

### M15 Proper-subset blindness

**Question.** What happens to the phase if one or more photons are absent?

**Understanding target.** Delete the lost vertices and observe that each remaining component is a path or isolated site. Use rephasing to make the two restricted Gram matrices identical. This makes every lower-count sector a common part of the experiment.

**Dependencies and connection.** M04, M11, M13–M14. Loss changes the probability of reaching the informative sector. [Model](../science/model.md)

### M16 Rotational symmetry and simultaneous diagonalization

**Question.** Why are the two full-batch spatial hypotheses commuting?

**Understanding target.** Rotate every matching of the ring by one site. This permutes matching terms without changing their weights, so the matching operator commutes with the sum of full-ring shifts. Identify where the common eigenbasis becomes available.

**Dependencies and connection.** M10, M14. The symmetry turns the spatial optimum into an explicit classical likelihood calculation. [Spatial information](../science/spatial-information.md)

### M17 The exact spectral floor

**Question.** What keeps the common spatial probabilities positive?

**Understanding target.** Use the internal vertex-and-edge label realization to isolate the no-collision contributions to the phase average. Relate the resulting floor to the matching polynomial at negative edge weight, and see why the alternating permutation vector attains it.

**Dependencies and connection.** M13–M16. This yields a uniform bound on the relative binary perturbation. [Spatial information](../science/spatial-information.md)

### M18 Information as a normalized trace

**Question.** How do the joint eigenvalues determine the spatial benchmark?

**Understanding target.** Write a common-eigenbasis score as the shift-sum eigenvalue over the matching eigenvalue. Averaging its square yields the normalized trace of the squared shift sum times the inverse matching operator.

**Dependencies and connection.** M09–M10, M16–M17. The statistical question becomes a trace estimate on a positive operator. [Spatial information](../science/spatial-information.md)

### M19 Building a path matching operator

**Question.** What happens when a site is appended to the end of a path?

**Understanding target.** Classify matchings by whether the last edge is absent or present. The first class uses the previous path operator and the second uses the operator two sites shorter multiplied by the last swap. Positivity comparisons bound the relative change.

**Dependencies and connection.** M14, M17–M18. The path recursion gives a way to study large rings without forming factorial-size matrices. [Spatial information](../science/spatial-information.md)

### M20 The missing first-order contribution

**Question.** Why is the inverse-trace increment of order r to the fourth power?

**Understanding target.** Expand the inverse using the relative perturbation from the new edge. The linear term moves the latest site, so it has zero normalized trace against the previous path algebra. The squared term supplies the leading change.

**Dependencies and connection.** M18–M19. The second-order effect in the swap weight sets the critical overlap scale. [Spatial information](../science/spatial-information.md)

### M21 From a path back to a ring

**Question.** How does adding the last edge affect the trace estimate?

**Understanding target.** Bound the effect of closing the ring by positive comparisons with the path. Removing an incident site also gives a path whose algebra fixes that site, which eliminates traces involving a nontrivial two-step rotation before the edges are restored.

**Dependencies and connection.** M17–M20. The comparison transfers the path trace asymptotics to the phase-sensitive spatial trace. [Spatial information](../science/spatial-information.md)

### M22 The critical overlap scale

**Question.** How do small inverse-trace changes accumulate over a long ring?

**Understanding target.** Combine the path increments and ring comparison to obtain the spatial coefficient 2 exp(a) when n times the fourth power of r tends to a finite value a. Explain why the comparison is uniform as r tends to zero.

**Dependencies and connection.** M19–M21. This sets the information scale against which the optical receivers are judged. [Spatial information](../science/spatial-information.md)

### M23 The spatial information rate at fixed overlap

**Question.** What replaces the critical approximation when r stays fixed?

**Understanding target.** Join two paths and compare the inverse trace of their joined operator to the product of the two separate inverse traces. Interpret the bounded joining correction as a certificate for a limiting per-site growth rate. Transfer that rate to the ring information.

**Dependencies and connection.** M18–M21. This gives a computable rate in the regime where the small-overlap approximation breaks down. [Spatial information](../science/spatial-information.md)

### M24 The Fourier residue law

**Question.** Why is this particular passive measurement so simple?

**Understanding target.** Show that only the first cyclic Fourier harmonics are biased by the sign, while the baseline residue is uniform. The phase perturbation is a cosine, giving coefficient 2 for the residue when the parameter is the amplitude multiplying the two shifts.

**Dependencies and connection.** M06–M09, M14, M16. This yields the constructive receiver and its exact information coefficient. [Fourier readout](../science/fourier-readout.md)

### M25 The full Fourier occupation density

**Question.** Where does additional information reside inside one residue class?

**Understanding target.** Start with the multinomial law of distinguishable photons. The matching terms multiply that baseline by symmetrized Fourier characters, while the signed perturbation depends on the residue. Explain how within-residue variations in the baseline change the likelihood.

**Dependencies and connection.** M08–M09, M14, M24. This turns the full-count analysis into a weighted inverse-moment calculation. [Fourier readout](../science/fourier-readout.md)

### M26 A uniform bound for the full record

**Question.** What prevents rare count patterns from overturning the weak-overlap result?

**Understanding target.** Trace how the average over identical-pair assignments bounds the Fourier baseline away from zero uniformly in the number of ports for r bounded away from one half. Character orthogonality then controls the mean-square deviation from the distinguishable baseline.

**Dependencies and connection.** M25. A uniform pointwise bound allows the calculation to use reciprocal probabilities. [Fourier readout](../science/fourier-readout.md)

### M27 The full-record fixed-overlap limit

**Question.** Does the complete Fourier record change the fixed-overlap scaling?

**Understanding target.** Identify the centered Fourier-root sum that has a Gaussian limit under the distinguishable baseline, and the role of its asymptotic independence from the residue. Use the inverse-moment calculation to obtain the fixed-overlap full-record coefficient $`2(1+r^2)^2/(1+2r^2)`$.

**Dependencies and connection.** M23–M26. At weak overlap with $`nr^4\to a`$, recover the efficiency $`e^{-a}`$. At fixed overlap compare the shot order of flat-amplitude networks with the exponentially improved spatial benchmark. The general non-flat case remains open. [Fourier readout](../science/fourier-readout.md)

### M28 From information to testing error

**Question.** How does the information coefficient predict the probability of a wrong decision?

**Understanding target.** Use the Hellinger affinity to bracket the cost for fixed error. Under the local limit, track the log likelihood mean and variance to obtain the asymptotic Gaussian testing error.

**Dependencies and connection.** M09–M10, M17–M18, M24–M27. For threshold detection, form the score against the baseline of the observed support, including lost shots and spurious clicks. [Sampling cost](../science/sampling-cost.md)

### M29 Every prepared batch counts

**Question.** Where does the factor involving transmissivity enter the optimal cost?

**Understanding target.** Combine the common lower-count sector with the complete-batch information and the loop amplitude r to the power n. Read the matched critical-scale budget $`\Theta((\eta^n r^{2n})^{-1})`$ in counted preparations and convert to photons by multiplying by the batch size.

**Dependencies and connection.** M11, M15, M22–M28. With ideal detectors explain why n clicks certify intact arrival. At weak overlap, derive the fraction $`e^{-1/(2\alpha)}`$ at $`M/n^2\to\alpha`$ and see how the marked-collision bound excludes better passive designs. [Sampling cost](../science/sampling-cost.md) · [Threshold readout](../science/threshold-readout.md)

### M30 When more detectors hurt

**Question.** Why can a smaller active detector array yield better precision even when it produces more collisions?

**Understanding target.** Separate the clean histories from all histories with exactly $`n`$ clicks. Show how the probability of each group enters the information and why losses reduce the optimal active width for equal Fourier splitting. For the general passive bound, explain why collisions constrain heavily used ports and false clicks constrain lightly used ports. Check why two vanishing phase moments exclude concentration around two points. Distinguish the three necessary and sufficient scales at weak overlap from the still open optimal constant at positive dark intensity.

**Dependencies and connection.** M12 and M22–M29. This connects the prepared-shot law to a detector design and to its limits. [Dark counts](../science/dark-counts.md) · [Finite tests](../verification/README.md#independent-dark-count-checks)
