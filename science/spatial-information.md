# Optimal reduced-spatial information

In a common eigenbasis of $`A`$ and $`B`$, let $`a,b`$ denote their eigenvalues. At zero cycle coefficient the probability of an eigenstate is $`a/n!`$ and its statistical score is $`b/a`$. The Fisher information per retained preparation about the real coefficient of $`B`$ is
```math
J_n=\tau(B^2A^{-1}).
```
This measurement is sufficient for both hypotheses, including any joint comparison on independently reduced batches. The statement follows from joint diagonality: any POVM on their product has outcome probabilities given by a classical randomization of their eigenbasis probabilities.

## Growth for overlaps tending to zero

On a path of $`k`$ vertices let $`H_k`$ be the positive matching sum with weight $`s`$, and set $`H_1=H_0=I`$. Relative to the regular representation on any larger set of labels, write $`Z_k=\tau(H_k^{-1})`$. The normalized trace is unchanged by this embedding. The transposition $`T`$ on the last edge commutes with $`H_{k-2}`$. Separating matchings that contain this edge gives $`H_k=H_{k-1}+sTH_{k-2}`$.

Set $`\lambda=\lambda_+`$, $`q=s/\lambda=1-\lambda`$, and $`X=sH_{k-1}^{-1/2}TH_{k-2}H_{k-1}^{-1/2}`$. Induction using the recurrence gives $`(1-q)H_{k-1}\preceq H_k\preceq(1+q)H_{k-1}`$. In fact $`-H_{k-2}\preceq TH_{k-2}\preceq H_{k-2}`$, and the induction lower bound $`H_{k-1}\succeq\lambda H_{k-2}`$ gives $`\lVert X\rVert\le q`$. The corresponding upper bound on $`H_{k-1}`$ gives $`\lVert X^{-1}\rVert\le (1+q)/s`$, by applying the same two-sided order bound to $`TH_{k-2}^{-1}`$.

In the trace identity below, the term linear in $`X`$ vanishes. All factors other than $`T`$ lie in the group algebra fixing the last vertex. A product of such factors with one $`T`$ has zero identity coefficient.
```math
Z_k=\tau\!\left[H_{k-1}^{-1}\left(I-X+X^2(I+X)^{-1}\right)\right].
```
The eigenvalues of $`X`$ thus give the two-sided bound
```math
1+\frac{s^2}{(1+q)^3}
\ \le\ \frac{Z_k}{Z_{k-1}}\ \le\
1+\frac{s^2}{(1-q)^3}.
```

To close the cycle add the wrap edge to the $`n`$-vertex path. Its matching contribution has relative norm at most $`w=s/\lambda^2\lt 1`$ because removing both endpoints costs two path extensions. Therefore $`A`$ is between $`(1-q)(1-w)H_{n-1}`$ and $`(1+q)(1+w)H_{n-1}`$ in operator order, with $`H_{n-1}`$ embedded by fixing one vertex. Since neither $`R^2`$ nor $`R^{-2}`$ fixes that vertex,
```math
\tau(B^2H_{n-1}^{-1})=2Z_{n-1}.
```
Taking inverses and tracing against $`B^2\succeq0`$ proves
```math
\frac{2Z_{n-1}}{(1+q)(1+w)}
\ \le\ J_n\ \le\
\frac{2Z_{n-1}}{(1-q)(1-w)} .
```
Consequently $`\log(J_n/2)=(n-2)s^2(1+O(s))+O(s)`$ as $`s\to0`$, uniformly in $`n\ge4`$. If $`nr^4\to a\lt \infty`$, then $`J_n\to2e^a`$. If $`r\to0`$ and $`nr^4\to\infty`$, then $`\log(J_n/2)\sim nr^4`$.

## Exact fixed-overlap growth rate

Take two paths on disjoint vertex sets of sizes $`m,n`$. Write $`P=H_m H_n`$ for the disconnected matching sum and $`K=H_{m-1}H_{n-1}`$ for the matching sum after removing the two endpoints joined by the new edge. Then $`H_{m+n}=P+sTK`$. Each endpoint removal used the preceding recurrence. Thus $`\lambda^2K\preceq P\preceq (1+q)^2K`$. The relative perturbation $`Y=sP^{-1/2}TKP^{-1/2}`$ has norm at most $`w`$. The linear term in the inverse trace vanishes again because $`T`$ lies outside the disconnected subgroup. The trace of $`P^{-1}`$ factorizes. Using $`Y^2(I+Y)^{-1}`$ gives
```math
c_r Z_m Z_n\le Z_{m+n}\le C_r Z_m Z_n,\qquad
c_r=1+\frac{s^2}{(1+q)^4(1+w)},\qquad
C_r=1+\frac{w^2}{1-w}.
```
For the lower bound one uses $`\lVert Y^{-1}\rVert\le(1+q)^2/s`$. All constants are finite for fixed $`r\lt 1/2`$. Superadditivity of $`\log Z_k`$, subadditivity of $`\log Z_k+\log C_r`$, and iteration on multiples of $`k`$ yield the rate and its finite certificate:
```math
\gamma(r)=\lim_{k\to\infty}\frac{\log Z_k}{k},\qquad
\frac{\log Z_k+\log c_r}{k}\le \gamma(r)\le
\frac{\log Z_k+\log C_r}{k}.
```
The interval width is $`O_r(1/k)`$. This is a finite evaluation procedure using a regular representation of size $`k!`$; it makes no efficient implementation claim. The comparison to the cycle gives $`J_n=\exp(n\gamma(r)+O_r(1))`$, with $`\gamma(r)\gt 0`$. The one-edge bounds also imply $`\gamma(r)=r^4(1+O(r^2))`$ near zero.
