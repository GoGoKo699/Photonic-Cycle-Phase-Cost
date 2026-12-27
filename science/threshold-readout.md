# Threshold Fisher information for a signed photonic cycle

In the [cycle model](model.md), prepare $`n\ge4`$ photons in distinct spatial inputs. Neighboring internal states on the overlap cycle have magnitude $`r`$, and the signed cyclic product is $`u=\pm r^n`$. The local family is $`(A+uB)/n!`$, with $`B=R+R^\dagger`$ for the cyclic input shift and $`A`$ the matching sum with edge weight $`s=r^2`$. Fisher information refers to $`u`$ at zero. The pointwise likelihood perturbation is bounded by $`2r^n/Z_C=o(1)`$, using the spectral floor $`A\succeq Z_C I`$, so the leading information applies uniformly on the full physical segment $`|u|\le r^n`$. The receiver applies a static passive isometry from the occupied inputs to $`M`$ detector modes, with vacuum ancillas and ideal on/off detectors.

For $`nr^4=O(1)`$, $`M/n^2\to\alpha\in(0,\infty)`$,

```math
J_{\mathrm{PNR,F}}=2+o(1),\qquad \sup_U J_{\mathrm{click},U}=2e^{-1/(2\alpha)}+o(1).
```

Equal fanout after the Fourier transform attains the supremum asymptotically. Under independent uniform pure loss with single-photon transmissivity $`0\lt\eta\le1`$, the optimum per prepared shot is $`2\eta^n(e^{-1/(2\alpha)}+o(1))`$, with the error inside parentheses uniform in $`\eta`$.

## Fourier achievability

Under the distinguishable reference, use iid uniform detector labels on $`M_0=n\lfloor M/n\rfloor`$ active modes. Each Fourier output has $`\lfloor M/n\rfloor`$ equal-weight children, each inheriting the phase $`\xi=\exp(2\pi i y/n)`$ of its parent $`y`$. The full-record derivative divided by its reference probability is $`b=2\mathrm{Re}\prod_i\xi_i`$. The [Fourier baseline formula](fourier-readout.md#uniform-floor-and-finite-information) gives $`J_{\mathrm{PNR,F}}=2+O(r^4)`$.

Exactly $`n`$ clicks identify the cycle phase from the support. Their distinguishable probability is $`(M_0)_n/M_0^n\to e^{-1/(2\alpha)}`$. Their contribution to reference information is twice that probability plus $`o(1)`$. Indeed $`b^2=2+2\mathrm{Re}\prod_i \xi_i^2`$. The final draw has mean zero phase square. Restricting it to fresh labels changes the average by $`O(n/M_0)`$. The baseline transfer below applies to this record after merging all other outcomes. The converse then shows that the remaining collision outcomes contribute $`o(1)`$ for equal fanout.

## Arbitrary passive receiver

For isometry $`U`$, put $`p_{ja}=|U_{aj}|^2`$, $`z_{ja}=\overline{U_{aj}}U_{a,j+1}`$, $`w_j=\sum_a|z_{ja}|`$, $`W=\prod_j w_j`$, $`q_{ja}=|z_{ja}|/w_j`$, and $`\xi_{ja}=z_{ja}/|z_{ja}|`$, with cyclic input indices. Choose unit phases at zero entries. If any $`w_j=0`$ the derivative is zero. Otherwise let $`Y_j`$ be independent draws of laws $`q_j`$, let $`C`$ be their support, and set $`X=\prod_j\xi_{jY_j}`$. Orthogonality gives $`\mathbb E_{q_j}\xi_j=0`$. The derivative at $`C`$ equals $`2W\mathbb P_q(C)\mathrm{Re}\mathbb E_q[X\mid C]`$. For each ordered output, the absolute oriented signal is the geometric mean of probabilities under the original intensity columns and the cyclically shifted columns. These two laws have the same support distribution $`P_I`$. Cauchy–Schwarz on each support yields $`P_I(C)\ge W\mathbb P_q(C)`$. Hence

```math
J_I\le4W\,\mathbb E_q[(\mathrm{Re}\mathbb E_q[X\mid C])^2].
```

It suffices to analyze subsequences with $`W`$ bounded below. The physical-baseline step treats $`W\to0`$. A positive lower bound on $`W`$ gives bounded intensity energy $`E=\sum_j\|\sqrt{p_j}-\sqrt{p_{j+1}}\|_2^2=2\sum_j(1-w_j)`$.

### Resolve the real score

Reveal the unordered detector pairs for $`k=\lfloor\sqrt n\rfloor`$ disjoint adjacent input pairs, plus the support of the remaining $`m=n-2k`$ labels. Their union recovers $`C`$. Bounded $`E`$ supplies enough disjoint good pairs $`j,j+1`$ with both consecutive Hellinger distances $`o(1)`$, uniformly by a slowly vanishing cutoff. Their laws $`q_j,q_{j+1}`$ are close in total variation to $`p_j`$. Also $`\mathbb E_{q_j}(\xi_j\xi_{j+1})=o(1)`$, since the phases telescope to the phase difference of columns $`j,j+2`$, and the weights are close to $`\sqrt{p_j p_{j+2}}`$, which gives zero by orthogonality.

For iid pair draws of law $`q_j`$, with $`f=\xi_j`$, $`g=\xi_{j+1}`$, the conditional phase is $`V=(f(a)g(b)+f(b)g(a))/2`$ and $`\mathbb E V^2=[\mathbb E f^2\,\mathbb E g^2+(\mathbb E fg)^2]/2`$. Its modulus is at most $`1/2+o(1)`$, also for the actual two laws. For continuity, express the complex moment by three projected-square norms of bounded real variables. Each squared norm is the supremum of $`\mathbb E(2hX-h^2)`$ over real record functions $`h`$ of matching bound, and is Lipschitz in total variation. The augmented posterior factors by independence. Its squared-modulus moment is at most $`\mathbb E|H_*|^2`$, for $`H_*`$ the collision-record posterior phase of the remaining labels. Its unconjugated second moment has modulus at most $`(1/2+o(1))^k`$. The identity $`4(\mathrm{Re} V)^2=2|V|^2+2\mathrm{Re} V^2`$ bounds $`J_I`$ by $`2W\mathbb E|H_*|^2+o(1)`$.

### Bound the complex collision posterior

Use only the $`m`$ remaining labels in this step. Put $`\bar q_a=m^{-1}\sum_j q_{ja}`$. Refine heavier outputs by equal splitting, preserving phases, to impose $`\bar q_a\le h=n^{-7/4}`$ and $`q_{ja}\le H=n^{-11/8}`$. This costs $`O(n^{7/4}+n^{15/8})=o(n^2)`$ extra modes. For the second bound use $`\sum_a\max_j q_{ja}=O(\sqrt n)`$, which follows from $`w_j\ge W`$ and $`\sum_a\max_j p_{ja}\le1+\sum_j\|p_j-p_{j+1}\|_1\le1+2\sqrt{nE}`$. Denote the refined number of modes by $`M'`$. The coarser supports are functions of the refined ones.

Define $`Q_j=\sum_a q_{ja}\bar q_a`$, $`\mu_j=\sum_a q_{ja}\bar q_a\xi_{ja}/Q_j`$, and $`b_j=|\mu_j|^2`$. The triple probability is $`O(m^3h^2)=o(1)`$. On a triple-free outcome choose an index uniformly from each double, hide it, and reveal the set $`D`$ of hidden indices and the remaining labels. Reveal the triple flag and all labels on a triple. The hidden values, given their refined record on no triples, are independent draws of weights $`q_{ja}`$ on the clicked support, conditioned to be distinct. This follows from the product probabilities and the same coin weight $`2^{-|D|}`$ for every consistent assignment.

The posterior phase of this refined record equals the revealed phase product times $`\prod_{j\in D}\mu_j`$ up to $`o(1)`$ in mean absolute error. To bound the empirical ratios, charge each hidden $`j`$ to events $`Y_j=Y_\ell=a`$ whose total weight over partners is at most $`mQ_j`$. Under such an event the uncollapsed sums $`\sum_i q_{j,Y_i}`$ and $`\sum_i q_{j,Y_i}\xi_{j,Y_i}`$ have means within $`O(H)`$ of $`mQ_j`$ and $`mQ_j\mu_j`$ and variance at most $`mHQ_j`$. Collapsing repeated labels changes each sum by at most $`H`$ times the number of repeat draws, of conditional mean $`O(1+m^2h)`$ by pair counting. Bound each ratio error by a constant times the sum of deviations divided by $`mQ_j`$, clipped at two. Sum over partners and indices and telescope the hidden phase product. This gives $`O(m^{3/2}\sqrt{Hh}+mH(1+m^2h))=o(1)`$. The event that an empirical denominator is below $`mQ_j/2`$ is covered by the same estimates. Above that floor each hidden distribution has atom sizes at most $`2H/(mQ_j)`$. The union bound for a repeated value among the independent hidden draws is at most $`\sum_{j\in D}(|D|-1)\,2H/(mQ_j)`$ when all empirical denominators are above that floor. Charge each hidden index to the same pair events and use $`\mathbb E[|D|\mid Y_j=Y_\ell=a]=O(1+m^2h)`$ by pair counting. The expected distinctness error is $`O(mH(1+m^2h))=o(1)`$. Jensen and bounded phase imply $`\mathbb E|H_*|^2\le\mathbb E\prod_{j\in D}b_j+o(1)`$.

For $`Q_{j\ell}=\sum_a q_{ja}q_{\ell a}`$, mark each colliding pair independently with probability $`1-(b_j+b_\ell)/2`$. Off the triple event the no-mark probability equals the expected product of the hidden $`b_j`$. By the [dependency-graph Poisson bound](https://doi.org/10.1214/aop/1176991491), it is $`e^{-\Lambda}+o(1)`$. Products of pair means and joint events for adjacent vertices give $`O(m^3h^2)`$ error, using $`\sum_\ell Q_{j\ell}\le mh`$ and $`\sum_a(\sum_j q_{ja})^3\le m^3h^2`$. The mean is

```math
\Lambda=\sum_{j\lt\ell}Q_{j\ell}\big(1-(b_j+b_\ell)/2\big)=\tfrac{m}{2}\sum_j Q_j(1-b_j)+o(1).
```

The omitted diagonal costs at most $`mH/2=o(1)`$. Let $`L_j=\sum_{a:\bar q_a>0}q_{ja}/\bar q_a`$. Weighted Cauchy–Schwarz gives

```math
Q_j(1-b_j)=\sum_a q_{ja}\bar q_a|\xi_{ja}-\mu_j|^2
\ge \frac{(\sum_a q_{ja}|\xi_{ja}-\mu_j|)^2}{L_j}\ge\frac1{L_j}.
```

The last step uses $`|\xi-\mu|\ge1-\mathrm{Re}(\bar\xi\mu)`$ and $`\sum_a q_{ja}\xi_{ja}=0`$. Since $`\sum_j L_j\le mM'`$, a second Cauchy–Schwarz shows $`\Lambda\ge m^2/(2M')+o(1)`$. This proves the required complex-posterior bound.

## Weak-overlap baseline transfer

For a record effect write $`a=P_A/P_I`$, $`b=\dot P/P_I`$, so $`|b|\le2`$ by the operator bound on $`B`$. Spectral Jensen gives $`\mathbb E_{P_I}a^{-2}\le\tau(A^{-2})=O(1)`$ for $`ns^2=O(1)`$. To bound this trace, extend the [path matching recurrence](spatial-information.md). With path extension $`H_k=H_{k-1}^{1/2}(I+X)H_{k-1}^{1/2}`$, put $`K=H_{k-1}^{-1}`$, $`Y=(I+X)^{-1}-I=-X+O(s^2)`$, where $`\|X\|=O(s)`$. The inverse-square trace is $`\tau(K^2)+2\tau(K^2Y)+\tau(KYKY)`$. The term $`\tau(K^2X)`$ vanishes because the final swap moves the new vertex and other factors fix it. The quadratic trace is bounded by $`\|Y\|^2\tau(K^2)`$. The resulting path factor per step is $`1+O(s^2)`$. The path-to-cycle operator comparison and eigenvalue monotonicity give a $`1+O(s)`$ closure factor. When $`W\to0`$, use $`J_I\le4W`$ and Cauchy–Schwarz with this bounded inverse moment to get $`J_A=o(1)`$.

For $`W`$ bounded below, show $`a\to1`$ in $`P_I`$-probability by cutting the overlap cycle into blocks of length between a fixed $`L`$ and $`2L`$. Let $`v_\sigma(y)=\prod_j U_{y_j,\sigma(j)}`$ for ordered output $`y`$. These vectors are orthonormal. For matching terms with amplitude vector $`w`$, the square root-weighted contribution on a record cell $`c`$ is $`\langle v_{{\rm id},c},w_c\rangle/\|v_{{\rm id},c}\|`$, zero on zero-mass cells. This is a contraction in $`w`$, so deleting matchings with crossing edges incurs divided-density $`L^2`$ error $`O(L^{-1/2})`$. Their squared amplitude weight is $`O((n/L)s^2(1+s^2)^n)`$.

The remaining baseline factors if the full occupation is supplied separately by input block. For a block of size $`\ell`$, higher matching orders have amplitude norm $`O_L(s^2)`$. For its first-order swap sum, replace the column magnitudes by the first column's magnitudes, holding phases fixed. Each product vector changes by $`O_L(\sqrt{E_b})`$, with $`E_b`$ the internal adjacent energy of that block. The cell norm of the proxy swap sum is bounded by $`(\ell-1)`$ times the proxy identity-vector cell norm, so changing the normalized cell projection costs $`O_L(\sqrt{E_b})`$ in $`L^2`$ as well. In the flat proxy each phase increment has mean $`O_L(\sqrt{E_b})`$ by original orthogonality. The centered swap statistic averages over $`\ell(\ell-1)`$ ordered pairs and has norm at most $`\sqrt{2/(\ell(\ell-1))}`$, by independence and centering. Restoring the means costs $`O_L(\sqrt{E_b})`$. Summing the swap edges gives first-order projected norm $`O(1)+O_L(\sqrt{E_b})`$.

The sum of block chi-square deviations is consequently $`O(ns^2/L)+o_L(1)`$, using $`\sum_b E_b=O(1)`$ and $`ns^4=o(1)`$. Product chi-square is at most the exponential of this sum minus one. Aggregating the block counts contracts the divergence. Include the deleted matchings by the $`L^2`$ triangle inequality, send $`n\to\infty`$ at fixed $`L`$, then send $`L\to\infty`$. The bounded inverse moment now gives $`\mathbb E_{P_I}|a^{-1}-1|\to0`$, hence $`J_A-J_I=o(1)`$.

## Loss and charge per preparation

Uniform independent pure loss can be moved to the input. Any proper surviving subset of the input cycle is a forest. Its Gram phases can be removed by rephasing, so every $`\lt n`$-photon sector is common to both signs. Write $`P_\eta(C)=\eta^nP_A(C)+(1-\eta^n)L(C)`$ for the combined baseline. The derivative is $`\eta^n\dot P(C)`$. Summing $`\eta^{2n}\dot P(C)^2/P_\eta(C)`$ gives $`J_\eta\le\eta^n J_{\rm intact}`$. On $`n`$-click records the loss law is zero, and equal fanout's contribution from those records attains this bound to leading order. PNR labels the intact sector exactly by photon number. In particular, the same leading retained fraction holds when both readouts are compared under the same loss.

## Independent dark clicks

At nonzero dark probability an extra click can replace a missing one. The [dark-count proof](dark-counts.md) uses the complex collision estimate above and a second constraint from false clicks. It gives the exact noise scale for nonvanishing information at weak overlap and a separate information formula for equal Fourier fanout.

## Relationship and references

The NOON threshold analysis bounds binary total variation through a posterior interference-phase modulus. The cycle requires the squared real score and permits a distinct label law for every input column. The sharp cycle converse uses independent revealed pairs to control the unconjugated second moment and marked collisions to control the modulus. In the two-branch NOON model, the sharp critical quantity is total variation and the attaining construction fans out one output arm. [NOON Threshold Readout](https://github.com/GoGoKo699/NOON-Threshold-Readout)

- [Number-resolving Fourier comparison](fourier-readout.md)
- [Finite threshold verification](../verification/README.md)
- [NOON threshold refinement](https://github.com/GoGoKo699/NOON-Threshold-Readout/blob/7c33993d03cb205f380b0676b548db4284ad7aa7/science/critical-window.md)
- [Arratia, Goldstein and Gordon, Poisson approximation, Theorem 1](https://doi.org/10.1214/aop/1176991491)
- [Kotowski et al., Gram Matrix Tomography, v1, §§II and IV, Eqs. (46)–(47)](https://arxiv.org/abs/2610.06736v1)
