---
title: Pseudospectra
---

@sec:ept-opening asked for the set of all eigenvalues of $A + E$ with a small $E$. That set is the pseudospectrum.

## Three definitions

The matrix $(z I - A)^{-1}$ is the resolvent of $A$ at $z$. At the eigenvalues we take $\lVert (z I - A)^{-1} \rVert = \infty$.

::: definition def:ept-pseudospectrum (Pseudospectrum)
Let $\varepsilon > 0$. The **pseudospectrum** $\Lambda_\varepsilon(A)$, or $\varepsilon$-pseudospectrum, is the set of $z \in \mathbb{C}$ with $\lVert (z I - A)^{-1} \rVert > 1 / \varepsilon$.
:::

::: lean def:ept-pseudospectrum
:::

::: theorem thm:ept-pseudospectra (Three equivalent definitions) {lean="none: the second set needs the smallest singular value of zI - A and the third the 2-norm of the perturbation, and Mathlib has no ordered singular values"}
For $\varepsilon > 0$ the following sets are equal:

1. $\Lambda_\varepsilon(A) = \{ z : \lVert (z I - A)^{-1} \rVert > 1 / \varepsilon \}$;
2. $\{ z : \sigma_{\min}(z I - A) < \varepsilon \}$;
3. $\{ z : z \text{ is an eigenvalue of } A + E \text{ for some } E \text{ with } \lVert E \rVert < \varepsilon \}$.
:::

::: proof
The first two sets are equal since $\lVert M^{-1} \rVert = 1 / \sigma_{\min}(M)$.

If $(A + E) v = z v$ with $\lVert v \rVert = 1$, then $\sigma_{\min}(z I - A) \le \lVert (z I - A) v \rVert = \lVert E v \rVert < \varepsilon$.

Conversely, let $\sigma = \sigma_{\min}(z I - A) < \varepsilon$ with $(z I - A) v = \sigma u$ for unit $u$, $v$. Then $E = \sigma u v^{*}$ has norm $\sigma$ and $(A + E) v = A v + (z I - A) v = z v$.
:::

The smallest singular triple of $z I - A$ gives the smallest perturbation that makes $z$ an eigenvalue, of rank one. The sets are open, and each component contains an eigenvalue (@exr:ept-pseudospectra-components).

::: proposition prop:ept-normal-pseudospectra (Pseudospectra of normal matrices) {lean="none: the second and third parts need the 2-norm of the resolvent through an eigenbasis and the condition number of V in the 2-norm, and Mathlib has no such bound"}
For every $A$, $\Lambda_\varepsilon(A)$ contains the union of the open discs of radius $\varepsilon$ about the eigenvalues. If $A$ is normal, it equals this union. If $A = V \Lambda V^{-1}$, it lies in the union of the discs of radius $\varepsilon \kappa(V)$.
:::

::: proof
If $\lvert z - \lambda_i \rvert < \varepsilon$, then $z$ is an eigenvalue of $A + (z - \lambda_i) I$, and the third definition applies. If $A = U \Lambda U^{*}$ with $U$ unitary, then $\lVert (z I - A)^{-1} \rVert = \lVert (z I - \Lambda)^{-1} \rVert = 1 / \min_i \lvert z - \lambda_i \rvert$, which exceeds $1 / \varepsilon$ exactly when $z$ is in one of the discs. The last claim is the Bauer-Fike theorem @eq:ept-bauer-fike applied to the third definition.
:::

For a nonnormal matrix the pseudospectra can be much larger than these discs.

## The Jordan block and the Grcar matrix

The pseudospectra of the Jordan block $J$ of order $n$ are discs about 0. For the unitary $D = \operatorname{diag}(1, e^{i \varphi}, \dots, e^{i (n - 1) \varphi})$, $D J D^{-1} = e^{-i \varphi} J$, so $\sigma_{\min}(z I - J)$ depends on $\lvert z \rvert$ only. The corner perturbation of @eq:ept-corner shows that the radius is at least $\varepsilon^{1/n}$.

In @fig:ept-pseudospectra-jordan each radius is a little above $\varepsilon^{1/16}$, which is $0.750$, $0.562$, $0.422$ and $0.316$. For $\varepsilon = 10^{-16}$ the radius is $0.10006$. This is the disc of @sec:ept-opening: a backward stable algorithm can return any point of it.

::: figure fig:ept-pseudospectra-jordan {fig=c3-ept-pseudospectra-jordan width=0.75}
The boundaries of $\Lambda_\varepsilon(J)$ for the Jordan block of order 16 and $\varepsilon = 10^{-2}$, $10^{-4}$, $10^{-6}$ and $10^{-8}$, from the outside in, are circles of radius $0.799$, $0.577$, $0.427$ and $0.318$. They were found by bisection and checked against the contours on a grid of $61 \times 61$ points. The dotted circle of radius $0.1$ is the boundary for $\varepsilon = 10^{-16}$.
:::

The Grcar matrix $G$ of order $N$ has $-1$ below the diagonal, and 1 on the diagonal and on the three diagonals above it. For $N = 32$ its eigenvalues have real parts in $[0.08, 1.66]$ and imaginary parts up to $2.25$ in modulus.

In @fig:ept-pseudospectra-grcar the set for $\varepsilon = 10^{-1}$ reaches $2.9$ up the imaginary axis, well above the eigenvalues, but misses 0, since $\sigma_{\min}(G) = 0.95$. The set for $\varepsilon = 10^{-5}$ still has points $0.11$ away from every eigenvalue, $10^{4}$ times $\varepsilon$. As $N$ grows, the eigenvalues move about while the pseudospectra settle down to a fixed region [@trefethen2005].

::: figure fig:ept-pseudospectra-grcar {fig=c3-ept-pseudospectra-grcar width=0.9}
The boundaries of $\Lambda_\varepsilon(G)$ for the Grcar matrix of order 32 and $\varepsilon = 10^{-1}$, $10^{-3}$ and $10^{-5}$, from a grid of $81 \times 71$ points, mirrored since $G$ is real. The black dots are the eigenvalues.
:::

## Computation on a grid

The second definition suggests contours of $\sigma_{\min}(z I - A)$ on a grid. A full SVD at each point costs $O(n^{3})$ flops. If $A = Q T Q^{*}$ is a Schur form, $z I - A$ has the singular values of the triangular $z I - T$. Inverse iteration on $(z I - T)^{*} (z I - T)$ costs $O(n^{2})$ flops per step.

::: algorithm alg:ept-pseudospectra-grid (Pseudospectra on a grid)
1. compute a complex Schur form $A = Q T Q^{*}$
2. for each grid point $z$:
3. | $v \leftarrow$ a unit start vector
4. | repeat until the estimate settles:
5. | | solve $(z I - T)^{*} w = v$ (lower triangular) and $(z I - T) u = w$ (upper triangular)
6. | | $s \leftarrow \lVert u \rVert$, $v \leftarrow u / s$
7. | $\sigma_{\min}(z I - A) \leftarrow 1 / \sqrt{s}$
8. draw the contours of $\log_{10} \sigma_{\min}$ at the levels $\log_{10} \varepsilon$
:::

`Schur` in `examples/C3/pspec/` computes $T$ by the shifted QR algorithm of C1, `SigmaMin` carries out lines 3 to 7, and `Grid` runs over a grid. The tests check the radius for $\varepsilon = 10^{-8}$ and that $\sigma_{\min}(z I - J)$ depends on $\lvert z \rvert$ only.

Do not balance $A$ first. Balancing is a diagonal similarity that is not unitary, and it changes the pseudospectra.

::: check chk:ept-pseudospectra
1. Describe $\Lambda_\varepsilon(A)$ for $A = \operatorname{diag}(0, 1)$ and $\varepsilon = 0.6$.
2. Find a matrix $E$ of norm $10^{-16}$ that makes $0.1$ an eigenvalue of $J_{16} + E$.
3. Why does a unitary similarity not change the pseudospectra?
:::
