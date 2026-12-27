# How dark counts change the useful detector budget

A loss or a collision leaves a detector silent. An unrelated click can hide the deficit. Even a record with one click per prepared photon may then carry little phase information. We first compute the information in the **entire set of clicks** for a Fourier receiver. We then show why increasing the number of ports without bound cannot compensate for excessive noise in any static passive receiver.

## Model and results

Use the [sparse cycle](model.md) with adjacent overlap amplitude $`r_n\in(0,1/2)`$ and real signed cycle coefficient $`u=\pm r_n^n`$. Each photon independently survives with probability $`\eta`$. Use a static passive isometry with vacuum auxiliaries and a budget of $`M`$ threshold detectors. Each detector independently fires spuriously with probability $`d`$ per preparation, independent of the photons. A detector reports one click if occupied or if it fires spuriously, with no flag identifying the cause. The receiver knows the parameters. Write $`J`$ for Fisher information about $`u`$ at zero per prepared batch, including every discarded batch. The [spectral floor](model.md#baseline-spectral-floor) ensures the same leading information throughout the physical interval when $`r_n\to r\lt 1/2`$.

**Equal Fourier fanout.** Split each Fourier output equally into the same number of children. Use $`m`$ active detectors in total, a multiple of $`n`$, and ignore unused ports. Suppose

```math
m/n^2\to\alpha\in(0,\infty),\quad
n(1-\eta)\to\gamma,\quad n^2d\to c,
```

where $`\gamma,c\ge0`$ are finite. Let $`r_n\to r\in[0,1/2)`$. Define

```math
x=\gamma+\frac{1}{2\alpha},\qquad b=c\alpha,
\qquad F(y)=\sum_{j=0}^\infty\frac{y^j}{(j!)^2}.
```

Then the full click record has limiting information

```math
J\longrightarrow
\frac{2(1+r^2)^2}{1+2r^2}
\frac{e^{-x-b}}{F(xb)}.
```

Keeping the identities of the clicked detectors only on trials with exactly $`n`$ clicks and pooling the rest attains this same limit. The factor $`1/F(xb)`$ accounts for the ambiguity from all ways that dark clicks can replace missing clicks. When $`c=0`$ the formula recovers the survival and collision factors. The first factor is the intact [full Fourier information](fourier-readout.md#exact-limit-at-fixed-overlap).

**Arbitrary passive designs.** In the weak-overlap window $`nr_n^4=O(1)`$, the best achievable information stays bounded away from zero precisely when

```math
M=\Omega(n^2),\qquad 1-\eta=O(1/n),\qquad d=O(1/n^2).
```

These scales allow the target error to be reached with $`O(r_n^{-2n})`$ prepared batches. The optimal constant over all passive designs with positive limiting dark intensity remains open. The fixed-overlap formula above concerns equal Fourier fanout.

## What survives conditioning on a click set?

Let $`Q`$ denote the reference experiment with distinguishable photons, the same loss and detector noise, and independent uniform detector labels for surviving photons. A detector $`a`$ inherits the root $`\zeta_a=\exp(2\pi i y/n)`$ from Fourier output $`y`$. Write $`L`$ for lost photons, $`K`$ for the number of survivors minus the number of distinct occupied detectors, and $`D`$ for dark clicks on empty detectors. The final set $`C`$ satisfies

```math
|C|=n-L-K+D.
```

Under $`Q`$, these three defects converge jointly to independent Poisson variables with means $`\gamma,1/(2\alpha),b`$. Indeed, the loss count has the binomial limit. Uniformly for bounded losses the expected number of colliding pairs tends to $`1/(2\alpha)`$. Pairs with a shared photon give total product and joint probability sums of order $`n^3/m^2`$, as does the triple bound. The [dependency-graph Poisson estimate](https://doi.org/10.1214/aop/1176991491) thus applies and the pair count equals $`K`$ except with vanishing probability. Conditional on the occupied set, $`D`$ is binomial with between $`m-n`$ and $`m`$ trials, giving its limit uniformly.

Let $`p_0=Q(L=K=D=0)`$ and $`p_n=Q(|C|=n)`$. Independence in the limit gives

```math
p_0\to e^{-x-b},\qquad
p_n\to e^{-x-b}\sum_{j\ge0}\frac{(xb)^j}{(j!)^2}.
```

The term with index $`j`$ counts $`j`$ deficits and $`j`$ new dark clicks. Detector exchangeability under $`Q`$ makes $`C`$ uniform at fixed size, even conditional on all three counts.

Let $`Z_i`$ be the true survivor roots with repetitions. The [Fourier density](fourier-readout.md#complete-occupation-record) and the blindness of all proper survivor sets give the probability derivative relative to $`Q`$ as

```math
B(C)=\mathbb E_Q\left[
2\,\mathbf{1}_{L=0}\,\mathrm{Re}\prod_i Z_i
\mid C\right].
```

In mean square under $`Q`$,

```math
B(C)=\mathbf{1}_{|C|=n}
\frac{p_0}{p_n}\,2\,\mathrm{Re}\prod_{a\in C}\zeta_a+o_{L^2}(1).
```

To prove this, restrict to bounded defect counts and no triples. On an intact trial, conditional on $`C,K,D`$ and this restriction, the sets of duplicated and spurious labels are uniform disjoint subsets of sizes $`K,D`$ in $`C`$. Correcting the product over clicks requires one extra root per duplicate and one conjugate per spurious label. Sampling those labels with replacement changes the expected product by $`O((K+D)^2/n)`$. With replacement it is a product of powers of the empirical first moment and its conjugate. The empirical moment of a uniform set of size $`n+O(1)`$ has mean square $`O(1/n)`$ since the population mean vanishes. Thus every fixed positive number of corrections gives vanishing mean square after projection. The bounded score and tight counts permit removal of the truncation. Only the clean term remains, weighted by its conditional probability under $`Q`$.

## The baseline at nonzero overlap

The physical baseline at $`u=0`$ has density $`a(C)`$ relative to $`Q`$. The information is $`\mathbb E_Q[B(C)^2/a(C)]`$. We need to show how the baseline changes when the detector sees several different survivor and dark histories as the same set.

Fix a surviving input set $`S`$ of size $`h`$. Before thresholding, each size-$`k`$ matching of its induced graph contributes the same Fourier polynomial $`D_k`$ in the $`h`$ actual roots, with the definition from [full counts](fourier-readout.md#complete-occupation-record). Averaging uniformly over output slots, the multiplier of $`s_n^kD_k`$, with $`s_n=r_n^2`$, is

```math
\frac{m_k(S)}{\binom hk\binom{h-k}k},
```

where $`m_k(S)`$ counts those matchings. Every retained edge still spans one step of the original input cycle. For $`h\ge3`$ a union of paths embeds in a cycle of length $`h`$ by placing the paths consecutively. This also covers the intact graph by equality. The coefficient is therefore bounded by the cycle coefficient. Orthogonality of the Laurent monomials under uniform detector draws gives the [same geometric mean-square tail](fourier-readout.md#complete-occupation-record), uniformly in the survivor set. The cases $`h\le2`$ contain at most one edge.

The [identical-pair argument](fourier-readout.md#uniform-floor-and-finite-information) gives the lower bound $`1-2s_n`$ in every sector. For $`h\ge2`$ the conditional bound is one minus twice the number of identical pairs divided by $`h`$, and their mean is at most $`h s_n`$ since at most $`h`$ edges survive. The smaller sectors have density one. The bound survives averaging over all histories giving $`C`$.

Put $`G_C=n^{-1/2}\sum_{a\in C}\zeta_a`$ and $`s=r^2`$. We claim that in $`Q`$-probability

```math
a(C)-A(G_C)\to0,\qquad
A(g)=\frac{1}{1+s}\exp\left(\frac{s|g|^2}{1+s}\right).
```

For fixed $`k`$ and bounded losses, $`m_k(S)\sim n^k/k!`$ uniformly, since deleting finitely many edges or disallowing touching pairs excludes only $`O_k(n^{k-1})`$ choices for each fixed loss bound. The multiplier is thus asymptotic to $`k!/n^k`$. The true root sum divided by $`\sqrt n`$ differs from $`G_C`$ by at most $`(K+D)/\sqrt n`$. The sum of the squared true roots divided by $`n`$ tends to zero in probability. The [Fourier coefficient extraction](fourier-readout.md#exact-limit-at-fixed-overlap), with $`h/n\to1`$, now gives the baseline through degree $`k_0`$ before projection as

```math
\sum_{k=0}^{k_0}(-s)^k L_k(|G_C|^2)+o_P(1),
```

using ordinary Laguerre polynomials. This approximation holds in mean absolute error too. The baseline truncations have bounded second moments by orthogonality. The polynomial approximants have bounded second moments because $`G_C`$ has uniformly bounded moments of every fixed order. This follows from bounded centered independent survivor roots and binomial domination of repeats and darks, with parameters $`(n,n/m)`$ and $`(m,d)`$ respectively. For the repeats, each next draw has conditional repeat probability at most $`n/m`$.

Conditional expectation on $`C`$ contracts the mean absolute error. Letting the truncation degree grow, the geometric tail controls the omitted baseline terms and the Laguerre generating series converges uniformly on bounded sets of $`G_C`$ to $`A(G_C)`$. Tightness proves the claim. The floor bounds both reciprocals, so they can be interchanged in the information integral with vanishing error.

Given $`|C|=n`$, the normalized root sum tends to a circular standard complex Gaussian. Couple uniform draws without replacement to independent draws by resampling repeats, changing a tight number of terms. The independent limit follows from the central limit theorem with mean zero and real and imaginary variances $`1/2`$. In the squared score the term containing the product of all squared roots integrates to zero in the limit. Indeed omit the final summand of $`G_C`$ in the smooth bounded reciprocal of $`A`$ at cost $`O(1/\sqrt n)`$. Given the first $`n-1`$ distinct detectors, the last squared root has mean of order $`n/m`$. For the limiting Gaussian $`G`$, its squared modulus has exponential law of mean one. Hence

```math
J=\frac{2p_0^2}{p_n}\mathbb E[1/A(G)]+o(1),
\qquad \mathbb E[1/A(G)]=\frac{(1+s)^2}{1+2s}.
```

This proves the stated law, including the vanishing contribution outside $`n`$ clicks. For a trial with exactly $`n`$ clicks, a decoder can use the real part of the product of the observed roots divided by $`A(G_C)`$ and use zero on other trials. Up to a positive constant this approximates the full likelihood score in baseline mean square. For this last statement one can also use the uniform second moment of $`a(C)`$ and boundedness of the reciprocal approximants to pass from $`Q`$ to the physical baseline.

## Choosing how many detectors to use

For $`c>0`$ maximize the equal-fanout limit by minimizing

```math
H(\alpha)=\gamma+\frac{1}{2\alpha}+c\alpha+\log F(y),
\qquad y=c/2+c\gamma\alpha.
```

Among positive finite width coefficients, the unique optimum $`\alpha_*`$ solves

```math
\frac12=c\alpha_*^2+
c\gamma\alpha_*^2\frac{F'(y_*)}{F(y_*)},
\qquad y_*=c/2+c\gamma\alpha_*.
```

Subtracting one half from the right side gives $`\alpha^2 H'(\alpha)`$. The right side increases continuously from zero to infinity. In fact $`yF'(y)/F(y)`$ is the mean of $`j`$ under weights proportional to $`y^j/(j!)^2`$. Its derivative with respect to $`\log y`$ is the variance, and $`\alpha^2/y`$ increases. The derivative of $`H`$ therefore changes sign exactly once. With $`\gamma=0`$ the optimum is $`1/\sqrt{2c}`$. With $`\gamma>0`$ use fewer detectors, since loss makes a dark click more likely to imitate complete arrival.

For a finite positive budget limit $`M/n^2\to\beta`$, use $`\min(\beta,\alpha_*)`$ rounded down to fit whole splitter groups. When $`c=0`$ use the full available width to leading order. Subquadratic active widths have vanishing information even at fixed overlap. Indeed the baseline floor bounds their information by the distinguishable-reference information divided by $`1-2s_n`$. At that reference, ignoring noise and allowing any small positive quadratic budget gives an upper bound tending to zero by the [ideal theorem](threshold-readout.md) as the budget coefficient decreases to zero.

Even with unlimited budget, superquadratic active widths give vanishing information for $`c>0`$. For equal fanout, all auxiliary label laws in the [false-click argument](#false-clicks-constrain-lightly-used-ports) below are uniform, with mean phase zero. Apply that argument directly to every port with $`t\to\infty`$, $`t=o(n)`$, $`t\le md`$. The injected mean per port is $`t/m\le d`$, and each conditional phase variance equals one. The resulting product tends to zero. The same baseline floor transfers this bound to fixed overlap, after revealing survival.

For example take $`c=\gamma=1`$ and $`r=0`$ in the limit. At $`\alpha=1`$, counting clean histories as if flagged would predict $`0.164170`$. The actual information is $`0.051861`$. Using $`\alpha_*\simeq0.543962`$ raises it to $`0.072477`$. These numbers are per preparation. The [testing law](sampling-cost.md#quadratic-threshold-detector-budget) uses that information directly.

## Why any passive design needs the dark-count bound

The equal-fanout formula proves sufficiency in the weak-overlap window. Choose a fixed positive quadratic width that fits and apply the formula along any convergent subsequence of the bounded loss and dark parameters. The limit is positive on their compact range. Necessity of the detector scale follows from the ideal theorem by the same budget monotonicity. Necessity of the loss scale follows by revealing survival. All damaged sectors give zero information, and intact [reduced-spatial information](spatial-information.md) is bounded in this window.

For the remaining necessity, assume along a subsequence that $`n^2d\to\infty`$ and that an intact noisy experiment retains information bounded below. Revealing survival reduces the general case to this intact question. We show that the detector phases would then need to concentrate near two points, contradicting column orthogonality.

### A posterior phase for nonidentical columns

Use the notation of the [arbitrary passive receiver](threshold-readout.md#arbitrary-passive-receiver). For input $`j`$ and port $`a`$, normalize the magnitudes of $`\overline{U_{aj}}U_{a,j+1}`$ by their sum $`w_j`$ over ports to form a probability law $`q_j`$, retaining their unit phases $`\xi_{ja}`$. Set $`W=\prod_j w_j`$. A zero factor kills the derivative. For independent $`Y_j\sim q_j`$, write

```math
X=\prod_j \xi_{jY_j},\qquad
R=\mathbb E|\mathbb E[X\mid C]|^2,
```

where $`C`$ is the support of the labels together with independent dark clicks. In this argument $`C`$ uses these auxiliary laws. A more informative observation from which $`C`$ can be simulated gives an upper bound on $`R`$ by conditional Jensen.

The reference probability dominates $`W`$ times the auxiliary probability before and after dark clicks by the [geometric-mean bound](threshold-readout.md#arbitrary-passive-receiver). Hence the information with distinguishable baseline satisfies $`J_I\le4WR`$. The [inverse moment bound](threshold-readout.md#weak-overlap-baseline-transfer) for the physical baseline ratio $`a=P_A/P_I`$ survives randomized postprocessing by convexity. The reference derivative density has modulus at most two, so Cauchy–Schwarz gives

```math
J_A\le2\sqrt{J_I\,\mathbb E_I[a^{-2}]},
\qquad \mathbb E_I[a^{-2}]=O(1).
```

Thus both $`W`$ and $`R`$ stay bounded below. In particular, the sum of squared Hellinger distances between adjacent intensity columns is bounded. Here and below a typical column means a uniformly sampled input index, with convergence in probability over that index.

### Two vanishing moments

Column orthogonality gives $`\mathbb E_{q_j}\xi_j=0`$. For all but a vanishing fraction of neighboring pairs, $`q_j`$ and $`q_{j+1}`$ are close in total variation and $`\mathbb E_{q_j}[\xi_j\xi_{j+1}]=o(1)`$ by the [two-step orthogonality estimate](threshold-readout.md#resolve-the-real-score).

Reveal the unordered labels for any collection of disjoint adjacent pairs and all remaining labels. The posterior second moment of the modulus factors over pairs. For two independent draws from $`q_j`$, the two orders are equally likely, so the pair contributes

```math
\frac{1+|\mathbb E_{q_j}[\xi_j\overline{\xi_{j+1}}]|^2}{2}.
```

The expression follows by squaring the modulus of the average of the two phase products. Replacing the second law by $`q_{j+1}`$ costs $`o(1)`$ on the good pairs by the bounded projection estimate in the same two-step argument. If the correlation modulus stayed below one by a fixed amount on a positive fraction of pairs, a disjoint collection of linear size would force $`R\to0`$. Thus for typical $`j`$ the phases $`\xi_{j+1}`$ and $`\xi_j`$ agree up to a constant phase in mean square under $`q_j`$, since the minimum squared distance is twice the deficit of the correlation modulus from one. The two-step estimate now gives

```math
\mathbb E_{q_j}\xi_j^2=o(1)
```

for typical $`j`$. This is a second constraint on the possible phases.

### Collisions constrain heavily used ports

Put $`\bar q_a=n^{-1}\sum_j q_{ja}`$. Choose $`t\to\infty`$ so slowly that $`t^2\le n^2d`$ and $`t=o(n^{1/8})`$. Call ports with $`\bar q_a\ge t/n^2`$ heavy and all others light.

For this bound omit darks and split ports as in the [complex collision estimate](threshold-readout.md#bound-the-complex-collision-posterior), retaining phases. Use all $`n`$ labels in that estimate. The earlier removal of pairs there was solely for the real-score bound. The complex estimate uses independent labels, unit phases and the two caps $`\bar q'_a\le n^{-7/4}`$, $`q'_{ja}\le n^{-11/8}`$ after splitting. The refined support simulates $`C`$ by merging children and adding darks. The marked-pair bound before its final detector-count inequality gives

```math
R\le \exp\left(-\frac n2\sum_j V_j\right)+o(1),
\qquad
V_j=\min_z\sum_a q'_{ja}\bar q'_a|\xi'_{ja}-z|^2.
```

Indeed $`V_j`$ is precisely $`Q_j(1-b_j)`$ in that bound. Hence $`\sum_j V_j=O(1/n)`$. For each column take a minimizing center $`z_j`$ in the closed unit disk. On refined ports above or at the heavy cutoff, removing the weight $`\bar q'_a`$ leaves mean squared error averaged over columns at most $`n\sum_j V_j/t=O(1/t)`$.

Children of heavy parents that fall below the cutoff have total mean mass $`o(1)`$. Indeed the number of added ports is $`O(n^{15/8})`$ from the bounded energy, independently of the starting width. The number of children of all split ports is at most twice the number added. Their subthreshold mass is at most $`O(t n^{-1/8})`$. Since each squared distance is at most four, undoing the splits yields for typical columns

```math
\sum_{a\ \mathrm{heavy}} q_{ja}|\xi_{ja}-z_j|^2=o(1).
```

### False clicks constrain lightly used ports

Return to the original ports. Generate independent Poisson numbers of fictitious labels for each input $`j`$ and light port $`a`$, with means $`(t/n)q_{ja}`$. The mean per light port summed over inputs is $`t\bar q_a\le t^2/n^2\le d`$. Thus the probability $`d_a'`$ of at least one fictitious label there is at most $`d`$. On heavy ports take $`d_a'=0`$.

For each input reveal its unordered multiset consisting of $`Y_j`$ and its fictitious labels. These independent records simulate $`C`$ by taking the union and adding independent clicks of probabilities $`(d-d_a')/(1-d_a')`$. This uses independent Poisson generation across ports and retains only the logical OR.

Let $`p_j`$ be the light mass of $`q_j`$, let $`v_j`$ be the mean phase conditional on a light port and put $`D_j=1-|v_j|^2`$ when $`p_j>0`$. Use zero for the mean and variance when the mass is zero. A two-element all-light multiset occurs with probability

```math
e^{-t p_j/n}\frac{t}{n}p_j^2.
```

Conditional on that event, the real and fictitious labels are independent draws from the same conditional law. The posterior phase is their average, also for a tie. Its expected squared modulus is $`1-D_j/2`$. Other events contribute at most one. Multiplying the per-input bounds and using $`1-y\le e^{-y}`$, positivity of the lower bound on $`R`$ forces

```math
\frac1n\sum_j p_j^2D_j=O(1/t).
```

Cauchy–Schwarz gives $`n^{-1}\sum_j p_j D_j=o(1)`$. The light part therefore also admits a single center for typical columns, with unnormalized squared error $`p_j D_j=o(1)`$.

### Contradiction

For a typical column write $`\xi=\xi_{jY_j}`$, $`z=z_j`$ and $`v=v_j`$. The two center estimates imply $`\mathbb E|(\xi-z)(\xi-v)|^2=o(1)`$ by bounding the other squared factor by four on each class. But expanding and using the first two vanishing moments gives

```math
\mathbb E|(\xi-z)(\xi-v)|^2
=1+|z+v|^2+|zv|^2+o(1).
```

This proves necessity. The first moment alone would allow equal masses at opposite phases and could not exclude the two centers. The [finite checks](../verification/README.md) illustrate that distinction and independently test the contamination calculation.
