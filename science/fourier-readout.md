# Fourier multiport readout

## Modular residue

Apply the discrete Fourier transform to the $`n`$ occupied modes and count every output photon. On a shot with all photons present, sum the output mode labels, with multiplicity, modulo $`n`$. This measures the eigenphase of the simultaneous input mode shift $`R`$. For a real cycle coefficient $`u`$, the finite distribution is
```math
p_u(k)=\frac{1+2u\cos(2\pi k/n)}{n}.
```
This follows because the normalized trace of $`R^j(A+uB)`$ is zero except at $`j=0,1,-1`$ modulo $`n`$. The matching sum has no term equal to a nonidentity cyclic shift. For $`n=4`$, the shift by two uses opposite-mode swaps, which are outside the cycle matching sum. For $`n\gt 4`$, a shift either has non-involutory cycles or swaps vertices separated by more than one. At $`j=\pm1`$ the signal term is $`u`$. The modular Fisher information at $`u=0`$ is exactly $`\sum_k(2\cos(2\pi k/n))^2/n=2`$. For the binary decision use the likelihood of the two signs. A simple mean of the cosine also gives the correct shot-cost order. Detected loss contributes a common outcome in either rule.

## Complete occupation record

Write $`Q`$ for the multinomial law of $`n`$ independent uniform Fourier output labels $`y_1,\ldots,y_n`$. Put $`z_j=e^{2\pi i y_j/n}`$ and
```math
D_k(y)=[x^k w^k]\prod_{j=1}^n(1+xz_j+w\overline{z_j}).
```
Each swapped adjacent input pair gives one root and one conjugate root on different output positions. Averaging over the original input permutations puts these factors uniformly on disjoint position sets. A $`k`$-edge cycle matching has $`\binom{n}{k}\binom{n-k}{k}`$ such placements. The number of size-$`k`$ cycle matchings is $`n\binom{n-k}{k}/(n-k)`$, from the path matching count with and without the wrap edge. The ratio is $`1/\binom{n-1}{k}`$. The resulting density with respect to $`Q`$ is $`a_n+u b`$, where
```math
a_n(y)=\sum_{k=0}^{\lfloor n/2\rfloor}
       \frac{s^k D_k(y)}{\binom{n-1}{k}},
\qquad
b(y)=2\mathrm{Re}\prod_j z_j.
```
These expressions are symmetric in the auxiliary ordered output labels, so they give the occupation-count density.

Distinct monomials in the matching sum are orthogonal under $`Q`$. Each coordinate exponent is $`0,\pm1`$ and these three residues are distinct for $`n\ge4`$. The nonconstant terms of $`b^2`$ have every exponent equal to $`+2`$ or every exponent equal to $`-2`$, so their pairing with the matching terms is zero. Hence $`\mathbb E_Q[b^2(a_n-1)]=0`$, and
```math
\mathbb E_Q[(a_n-1)^2]
=\sum_{k\ge1}s^{2k}\frac{\binom nk\binom{n-k}k}{\binom{n-1}k^2}
\le\frac{4s^2}{1-s^2}.
```
The inequality follows from $`\binom{n-k}k\le\binom nk`$ and $`n/(n-k)\le2`$. The same computation bounds every tail past degree $`K`$ by $`4s^{2K+2}/(1-s^2)`$.

## Uniform floor and finite information

In the internal-label realization in the [model](model.md), each multiset of labels has a unique assignment to inputs except the two all-edge orientations. The alternating-cycle argument also applies to multisets with repeats: the endpoints of a repeated edge label are already fixed. Condition on an assignment with $`L`$ repeated edge labels. There are $`L`$ mutually distinguishable pairs of identical photons from adjacent modes, with the remaining photons distinguishable from everything else. The all-edge ambiguity yields the distinguishable law in the sign-averaged baseline and has $`L=0`$.

The relative count density for $`L`$ such pairs is the average over uniformly assigned output slots of the product of their factors $`1+\mathrm{Re}(z_i\overline{z_j})`$. These factors follow by summing the two orientations inside each identical pair. If $`N`$ slots remain before assigning the next pair, the conditional average of its factor is at least $`(N-2)/(N-1)`$. Indeed, the sum over ordered distinct slots of $`\mathrm{Re}(z_i\overline{z_j})`$ is $`\left|\sum_i z_i\right|^2-N`$. Backward conditioning with the nonnegative factors bounds the product average below by the product of these lower bounds. Replacing each by $`(N-2)/N`$ telescopes to $`1-2L/n`$. Each input edge is repeated with probability $`s`$, so $`\mathbb E L=ns`$. It follows that $`a_n(y)\ge1-2s`$ for every record. The information is therefore
```math
J_{\mathrm F}=\mathbb E_Q[b^2/a_n]
=2+\mathbb E_Q[b^2(a_n-1)^2/a_n]
=2+O(s^2)
```
uniformly over all $`n`$ as $`s\to0`$. The middle equality follows by expanding $`1/a_n=1-(a_n-1)+(a_n-1)^2/a_n`$. For any $`r\lt 1/2`$, one also has $`2\le J_{\mathrm F}\le 2/(1-2s)`$.

## Exact limit at fixed overlap

Let $`G_n=n^{-1/2}\sum_j z_j`$. The bounded, centered roots have unit second moment and vanishing unconjugated second moment. The triangular-array central limit theorem gives $`G_n`$ converging in law to a circular complex normal $`G`$ with $`\mathbb E|G|^2=1`$. Also $`n^{-1}\sum_j z_j^2\to0`$ in probability by the variance bound. For bounded complex $`t,v`$, expand the logarithm of
```math
\prod_j\left(1+\frac{t z_j+v\overline{z_j}}{\sqrt n}\right).
```
The linear term is $`tG_n+v\overline{G_n}`$, the quadratic term is $`-tv+o_{\mathbb P}(1)`$, and the cubic remainder is $`O(n^{-1/2})`$ uniformly on compact sets. Cauchy coefficient extraction shows, jointly for any finite set of $`k`$, that $`D_k/n^k`$ converges in law to the corresponding coefficient in $`\exp(tG+v\overline G-tv)`$. This coefficient equals $`(-1)^k L_k(|G|^2)/k!`$, where $`L_k(x)=\sum_{j=0}^k\binom{k}{j}(-x)^j/j!`$. With $`n^k/\binom{n-1}k\to k!`$ and the uniform geometric tail above, the law of $`a_n`$ tends to that of
```math
a_\infty(G)=\sum_{k\ge0}(-s)^k L_k(|G|^2)
=\frac{1}{1+s}\exp\left(\frac{s|G|^2}{1+s}\right).
```
The equality follows from the geometric binomial series for each power of $`|G|^2`$. The double sum is absolutely convergent for fixed $`G`$ and $`s\lt 1`$. The finite truncation convergence and the uniform mean-square tail justify the law limit.

The residue $`\sum_j y_j\bmod n`$ is uniform and independent of the first $`n-1`$ labels. Omitting the last root changes $`G_n`$ by at most $`1/\sqrt n`$. Thus the residue phase and $`G`$ are independent in the joint limit, and the coefficient argument gives the same independence with $`a_\infty(G)`$. Since $`a_n\ge1-2s`$, bounded convergence in law applies to $`\mathbb E_Q[b^2/a_n]`$. The squared magnitude $`|G|^2`$ is exponentially distributed with mean one, so the exact limit is
```math
\lim_{n\to\infty}J_{\mathrm F}
=2(1+s)\int_0^\infty e^{-v} e^{-sv/(1+s)}\,dv
=\frac{2(1+s)^2}{1+2s}.
```
Thus the complete record improves on residue-only scoring by a finite factor at fixed overlap. It has the same exponential gap from general reduced-spatial measurements. The fixed-overlap optimization over general passive networks remains open.

## Other flat-amplitude interferometers

The floor argument extends to any passive isometry whose output-row modulus is independent of the occupied input mode. The rows may have different magnitudes and the device may use vacuum inputs. Under the distinguishable law each labeled output has the same one-photon distribution regardless of the input, so assigning output slots for an internal label component remains uniform. The interfering pair on edge $`e`$ has factor $`1+\mathrm{Re}(z_i^{(e)}\overline{z_j^{(e)}})`$, where $`z_i^{(e)}`$ is the difference of the two input column phases, expressed as a unit complex number on the $`i`$-th output slot. Its conditional average obeys the same bound. Thus the baseline density $`a`$ relative to the distinguishable law is again at least $`1-2s`$.

For a count effect $`E`$ pulled back to the permutation subspace, the distinguishable probability is $`\tau(E)`$. On its support the signal density is $`\tau(EB)/\tau(E)`$. Cauchy–Schwarz gives $`\tau(EB)^2\le \tau(E)\tau(EB^2)`$. Summing over effects bounds the mean squared signal density under the distinguishable law by $`2`$. Hence every flat-amplitude network has information at most $`2/(1-2s)`$ and absolute signal density at most $`2`$. This full-occupation bound uses flat amplitudes. At weak overlap, the [threshold theorem](threshold-readout.md) treats all static passive isometries at a fixed detector budget.
