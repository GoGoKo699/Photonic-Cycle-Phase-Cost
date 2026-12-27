# Scientific account

The source emits one photon per input mode. The overlap graph of their internal states is a cycle, and the hypotheses differ in the sign of the full cyclic product. The receiver observes spatial modes. It cannot observe internal states or the loss environment.

| Question | Account |
| --- | --- |
| What state and loss model does the receiver see? | [Model and exact spatial state](model.md) |
| What is the optimum in the reduced-spatial experiment? | [Optimal reduced-spatial information](spatial-information.md) |
| What do the modular and full Fourier outputs retain? | [Fourier multiport readout](fourier-readout.md) |
| What does threshold detection preserve at quadratic detector count? | [Sharp threshold readout](threshold-readout.md) |
| When can extra detectors hurt under independent dark counts? | [Noise scales and optimal equal fanout](dark-counts.md) |
| How does information determine the prepared-shot budget? | [Prepared-shot cost](sampling-cost.md) |

The reduced state diagonalizes jointly under the two hypotheses. Its information reduces to the inverse of a matching sum on a cycle. An inverse-trace recurrence for paths gives a critical crossover and an exact fixed-overlap growth rate. The count law in a Fourier multiport has a different limit because the matching characters are averaged over photon-count assignments. Comparing the two limits quantifies the extra preparations consumed by Fourier counting, including shots with loss.

With ideal threshold detectors, the [collision proof](threshold-readout.md) compares equal Fourier fanout with every static passive isometry at the same detector budget. A collision-free support attains the weak-overlap limit. An occupied-mode record with one click per prepared photon also certifies survival under uniform loss. Dark clicks break this inference. The [noisy analysis](dark-counts.md) counts the contaminating histories, computes the information retained by equal fanout and proves the three necessary scales for general passive networks at weak overlap.

Read the [learning map](../learning/MILESTONES.md) for a guided route or the [verification notes](../verification/README.md) for finite checks.
