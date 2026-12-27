# Prepared-shot cost

Let $`\epsilon=r^n`$, $`p=\eta^n`$, and $`J`$ be the no-loss information for the chosen sufficient spatial readout, the full Fourier record, or its modular residue. Conditional on survival, each pair of likelihoods has the form $`P_\pm=P_0(1\pm\epsilon S)`$, with $`\mathbb E_0 S=0`$ and $`\mathbb E_0 S^2=J`$. For the unrestricted eigenbasis measurement $`S=b/a`$. For the full Fourier count $`S=b(y)/a_n(y)`$, and for the modular record $`S=2\cos(2\pi k/n)`$. Under loss the score is zero. Each of these likelihoods has the same charged-shot affinity formula
```math
\mathcal A=1-p\,\mathbb E_0[1-\sqrt{1-\epsilon^2 S^2}].
```
The expectation here is conditional on survival. For the physical Fourier measurement an experimenter only needs the actual photon count to recognize survival. All remaining records have the same law under both hypotheses.

## Fixed error and fixed overlap

The inequality $`x^2/2\le1-\sqrt{1-x^2}\le x^2`$ on $`[-1,1]`$ gives
```math
\frac{p\epsilon^2 J}{2}\le 1-\mathcal A\le p\epsilon^2 J.
```
For $`m`$ independent preparations, the affinity is $`\mathcal A^m`$. The equal-prior error is at most $`\mathcal A^m/2`$ and at least $`(1-\sqrt{1-\mathcal A^{2m}})/2`$, by the standard Hellinger and total variation inequalities. Thus for any fixed error in $`(0,1/2)`$ the optimum order for that readout is $`(\eta^n r^{2n}J)^{-1}`$ as $`n\to\infty`$. The eigenbasis measurement establishes this optimum for all reduced-spatial measurements. Its lower bound therefore also covers adaptive within-batch passive interferometry.

If $`nr^4`$ remains bounded and $`n\to\infty`$, the unrestricted cost and both Fourier costs are $`\Theta((\eta^n r^{2n})^{-1})`$. At fixed $`r\in(0,1/2)`$, the exact unrestricted shot exponent is instead
```math
m=\Theta\!\left((\eta r^2 e^{\gamma(r)})^{-n}\right).
```
The constants at fixed $`r`$ may depend on $`r`$ and the target error. The [spatial estimate](spatial-information.md) computes $`\gamma(r)`$ to arbitrary additive accuracy. The floor on $`A`$ gives $`r^2e^{\gamma(r)}\le r^2/\lambda_+\lt 1`$. The Fourier shot exponent stays $`(\eta r^2)^{-n}`$ with or without compressing the record. This result compares a specific optical receiver to general spatial measurements. It leaves open whether another passive interferometer can achieve the improved exponent.

## Critical efficiency and the exact testing constant

For the sequences above, $`\max|\epsilon S|\to0`$ uniformly, by the baseline floor for the full spatial states and the constant floor for Fourier counts. Suppose $`m p\epsilon^2 J\to\kappa`$ with $`0\lt \kappa\lt \infty`$. Let $`S=0`$ on loss shots for the following likelihood calculation. The log likelihood per shot is $`2\epsilon S+O(|\epsilon S|^3)`$. Under the two alternatives its total leading mean is $`\pm2m p\epsilon^2J`$, its variance is $`4m p\epsilon^2J(1+o(1))`$, and the sum of the expected absolute remainders is $`o(1)`$. To obtain the mean, change measure from the common zero-coefficient baseline by the factor $`1\pm\epsilon S`$. For variance and the remainder use the uniform bound on $`|\epsilon S|`$. This same bound gives the Lindeberg condition for the centered triangular array. Consequently the log likelihood converges under the signs to normals with means $`\pm2\kappa`$ and variance $`4\kappa`$. The equal-prior likelihood test has limiting error $`\Phi(-\sqrt\kappa)`$.

At critical scaling $`nr^4\to a\lt \infty`$, the two Fourier informations tend to $`2`$ and $`J_n\to 2e^a`$. For fixed target error $`\delta\in(0,1/2)`$, the asymptotic optimal shot count is $`[\Phi^{-1}(1-\delta)]^2/(p\epsilon^2 J)`$. This follows by sandwiching the target error with the normal limit at constants just above and below its unique crossing. The Fourier receiver therefore needs $`e^a`$ times as many prepared batches as the best reduced-spatial receiver, including the limiting equality at $`a=0`$.

## Quadratic threshold-detector budget

For a threshold record, use the charged-shot score, defined by the derivative divided by the full baseline including losses. The same affinity bounds and likelihood limit apply with $`pJ`$ replaced by the Fisher information of that record. Loss and collision can produce the same output on finite shots, so the charged-shot score uses the mixed baseline directly.

For ideal threshold detectors with $`nr^4=O(1)`$ and $`M/n^2\to\alpha\in(0,\infty)`$, the optimum over static passive threshold receivers has charged-shot information $`2\eta^n e^{-1/(2\alpha)}(1+o(1))`$. Equal Fourier fanout attains it using the records with $`n`$ clicks. At target error $`\delta`$, the optimal static threshold shot count is therefore

```math
\frac{[\Phi^{-1}(1-\delta)]^2 e^{1/(2\alpha)}}{2\eta^n r^{2n}}\,(1+o(1)).
```

At the same loss, this is $`e^{1/(2\alpha)}`$ times the full Fourier number-resolving shot count asymptotically. [Threshold proof](threshold-readout.md)

With independent dark clicks the full-record information already includes loss. In the [equal-fanout limit](dark-counts.md#model-and-results) write $`J_{\mathrm{click}}`$ for that positive limit. The required number of preparations at fixed target error is

```math
\frac{[\Phi^{-1}(1-\delta)]^2}{r_n^{2n}J_{\mathrm{click}}}\,(1+o(1)).
```

There is no further survival factor. Relative to intact Fourier counting the shot multiplier is $`e^{x+b}F(xb)`$. At weak overlap, a static passive threshold design can keep this multiplier bounded precisely under the [three noise and budget conditions](dark-counts.md#model-and-results). If information tends to zero along a subsequence, the affinity bound rules out a bounded multiplier there. The best positive-dark constant over passive networks is undetermined.

## Optimum over flat-amplitude networks

For every fixed flat-amplitude optical setting the bound $`J\le 2/(1-2r^2)\le4`$ holds. Therefore the conditional affinity after any common classical history is at least $`1-4p\epsilon^2`$, including when the next setting is randomized. Summing path likelihoods recursively gives transcript affinity at least $`(1-4p\epsilon^2)^m`$. The same total variation bound proves the matching shot lower bound for adaptive flat-amplitude networks. The Fourier modular test achieves this order for all $`0\lt r\lt 1/2`$, uniformly in $`r`$ in the asymptotic shot scale. For $`r\to0`$ the per-setting upper information bound tends to $`2`$. This identifies a physical class for which the fixed-overlap exponential gap persists, while leaving arbitrary passive networks outside this converse.
