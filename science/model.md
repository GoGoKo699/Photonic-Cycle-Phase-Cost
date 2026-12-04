# Model and exact spatial state

## Specimens and receiver

A preparation sends one photon into each of $`n\ge4`$ labeled spatial input modes. Its internal state is the product of pure rays $`\lvert\phi_j\rangle`$. Adjacent rays have overlap amplitude $`0\lt r\lt 1/2`$ on the cycle $`C_n`$. All other off-diagonal overlaps vanish. The phase of the cyclic product is either $`0`$ or $`\pi`$, with equal priors. The Gram matrix is strictly positive by diagonal dominance under either promise. Internal degrees of freedom and the loss environment are inaccessible.

The passive receiver can apply a lossless spatial interferometer within each preparation and measure the output occupation numbers. Later optical settings can depend on previous classical records. For the unrestricted comparison, the receiver is given the reduced spatial density operator of each preparation. Arbitrary POVMs on such operators, including joint measurements over their tensor products, are allowed. Coherent mixing of raw photons from different preparations would act before the separate internal traces and is outside this comparison.

Each photon is transmitted independently with the same probability $`\eta\in(0,1]`$. One shot costs one prepared batch, including shots with losses. Photon consumption is $`n`$ times the number of shots.

## Permutation model

Let $`D=n!`$. The first-quantized spatial state is supported on the $`D`$ strings obtained by permuting the distinct input labels. Use $`P_\sigma`$ for the unitary that applies a permutation of the **mode labels** to every string. These unitaries form the regular representation. Write $`\tau(X)=\mathrm{Tr}(X)/D`$, so $`\tau(P_\sigma)`$ equals one for the identity and zero otherwise.

Bosonic symmetrization gives amplitudes $`D^{-1/2}`$ on the $`D`$ strings, with an internal product vector permuted in the same way as each string. Tracing those products against each other gives the Gram weights $`\prod_j\langle\phi_j\mid \phi_{\sigma(j)}\rangle`$, up to inversion of the permutation according to the indexing convention. On the cycle, the permutations with nonzero weights consist of fixed points and disjoint adjacent swaps, or one of the two orientations of the full cycle. The swap weight is $`s=r^2`$. A matching $`M`$ of cycle edges defines $`P_M`$, the product of its commuting swaps. For the forward shift $`R`$, write

```math
A=\sum_{M\subset C_n\ \mathrm{matching}} s^{|M|}P_M,\qquad
B=R+R^\dagger,\qquad \epsilon=r^n.
```

The two pre-loss reduced states are $`(A+\epsilon B)/D`$ and $`(A-\epsilon B)/D`$. Swapping the two possible conventions for the forward shift leaves $`B`$ unchanged. Rotation permutes cycle matchings, so $`R`$ commutes with $`A`$. Both hypotheses therefore commute. The trace of $`B`$ vanishes and $`\tau(B^2)=2`$.

## Common state in the loss sectors

Uniform loss commutes with any passive spatial interferometer. Moving the loss to the input leaves each occupied subset with a probability independent of the hypothesis. Every proper induced subgraph of the cycle is a forest. Rephasing each internal ray along its tree edges makes the Gram matrices identical on that subset under the two hypotheses. This phase choice leaves the reduced spatial operator unchanged. Consequently all sectors with fewer than $`n`$ photons are common. The $`n`$-photon sector occurs with probability $`\eta^n`$. It retains the entire distinction.

## Baseline spectral floor

Write
```math
\lambda_\pm=\frac{1\pm\sqrt{1-4s}}{2},\qquad Z_C=\lambda_+^n+\lambda_-^n.
```
Then $`A`$ has minimum eigenvalue $`Z_C`$. To see the lower bound, assign each ray an orthogonal private label of squared amplitude $`1-2r`$ and two shared edge labels of squared amplitude $`r`$ each. Phases of these amplitudes can realize either cycle sign. Expand the symmetrized state in these labels and trace out the internal systems. An unordered label multiset without a repeated label determines its label-to-input assignment uniquely, unless all the selected labels are edges forming the entire cycle. To verify this, take the symmetric difference of two assignments. Every changed photon exchanges one edge label for another, so the alternating sequence of changed assignments must close into a cycle of the support graph. All edges in that cycle are then selected, with the two orientations as the only assignments. A unique collision-free multiset contributes a multiple of $`I/D`$. The all-edge multiset contributes $`r^n(2I\pm B)/D`$. Averaging the two signs leaves $`2r^n I/D`$.

A repeated edge label is the event that both its endpoints select it. Its probability is $`s`$. Adjacent such events are disjoint, and events on vertex-disjoint edges are independent. Inclusion–exclusion for no repeated label gives the matching sum with edge weight $`-s`$. The path recurrence with roots $`\lambda_\pm`$, closed with the wrap edge, gives $`Z_C`$ for this sum. All remaining label multisets have positive operator contributions, proving $`A\succeq Z_C I`$. The alternating vector assigns the sign of the permutation to each string. Every swap acts as minus one on it, so $`A`$ attains $`Z_C`$ on this vector.

In particular $`2\epsilon/Z_C`$ tends to zero at fixed $`r\lt 1/2`$ or along $`r\to0`$. The inequality $`r\lt \lambda_+`$ for $`r\lt 1/2`$ makes the likelihood expansion uniform.
