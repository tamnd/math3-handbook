---
title: A picture of rank
---

A blurred photograph is a sharp one seen through a matrix. In one dimension, let a signal $x$ have 64 values at the points $t_j = (j - \tfrac12)/64$, and let each blurred value be a weighted mean of its neighbours with Gaussian weights:
$$ b = A x , \qquad a_{ij} = \frac{1}{s \sqrt{2 \pi}} \exp\Bigl( -\frac{(i - j)^{2}}{2 s^{2}} \Bigr) , \qquad s = 3 . $$ {#eq:svdc-blur}
The function `Blur(64, 3)` builds this matrix. It is symmetric and positive definite, so in exact arithmetic its rank is 64. @fig:svdc-opening shows its singular values as computed in double precision.

::: figure fig:svdc-opening {fig=c3-svdc-opening width=0.9}
The singular values of the blurring matrix @eq:svdc-blur of order 64, computed in double precision, on a log scale (accent dots). The grey circles are the singular values of the same matrix after each entry was multiplied by $1 + 2^{-53} r$ with $r$ random in $(-1, 1)$. The two sets agree to 1% down to $\sigma_{60}$, and the last three values differ. The dashed line is $64 \varepsilon_{\mathrm{mach}} \sigma_1 \approx 1.4 \cdot 10^{-14}$, with 57 values above it.
:::

The largest value is $\sigma_1 = 0.9903$. From $\sigma_{30}$ on, each value is smaller than the one before by a factor between 2 and 4. Near $\sigma_{61} \approx 2 \cdot 10^{-16}$ the fall stops, and the last values level off near $5 \cdot 10^{-17}$. The exact values go on falling. The computed ones have hit the level of rounding: a change in the entries of the size of one rounding error moves them by 10% or more.

So what is the rank of this matrix? Three answers are reasonable.

- 64, the exact rank. No program can confirm it, since the smallest computed values are noise.
- 57, the number of values above $64 \varepsilon_{\mathrm{mach}} \sigma_1$, where $\varepsilon_{\mathrm{mach}} = 2^{-52} = 2u$ is the machine epsilon. A tolerance of this kind, with the order of the matrix as the factor, is the default of `rank` in MATLAB and NumPy.
- 44, the number of values above $10^{-8}$. If the entries of $A$ come from measurements with eight correct digits, the matrix cannot be told apart from one of rank 44.

The rank of a computed or measured matrix is a property of the matrix together with a tolerance. Section @sec:svdc-rank makes this precise as the numerical rank. The tolerance is meaningful because of @thm:svdc-perturbation: no singular value moves by more than $\lVert E \rVert_2$ when $A$ changes by $E$.

The same matrix makes a hard problem. Given a blurred and noisy $b$, recovering $x$ means solving $A x = b$ with a matrix whose condition number is above $10^{16}$. Section @sec:svdc-regularization solves it by filtering the SVD.

::: check chk:svdc-opening
1. Why is the matrix @eq:svdc-blur nonsingular in exact arithmetic?
2. How many of its singular values lie above $10^{-8}$, and what does that number mean?
3. What is $64 \varepsilon_{\mathrm{mach}}$ in terms of the unit roundoff $u$?
:::
