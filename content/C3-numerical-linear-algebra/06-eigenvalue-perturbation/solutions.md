---
title: Solutions
---

## Check yourself

::: answer chk:ept-opening
1. The characteristic polynomial is $z^{8} - 10^{-16}$, so the eigenvalues are $10^{-2} e^{2 \pi i k / 8}$, of modulus $0.01$.
2. $T$ is symmetric, so its eigenvector matrix is orthogonal and $\kappa(V) = 1$.
3. No. Every point of the disc of radius about $0.1$ is an eigenvalue of a matrix within $10^{-16}$ of $J_{16}$.
:::

::: answer chk:ept-left-right
1. $y = e_2$ and $x = (c, 1)$, so $\lvert y^{*} x \rvert = 1$ and $\kappa(2) = \lVert x \rVert = \sqrt{1 + c^{2}}$.
2. $A x = \lambda x$ with real $\lambda$ gives $x^{*} A = \lambda x^{*}$, so $y = x$.
3. About $\lVert E \rVert$ over the gap $0.001$, that is $10^{-3}$ radians.
:::

::: answer chk:ept-normality
1. $A$ is triangular with the two ones in $N$, so $\operatorname{dep}(A) = \sqrt{2}$.
2. Then $A = Q D Q^{*}$ with $D$ diagonal, and $D$ commutes with $D^{*}$.
3. $\theta = 2 \cdot 10^{-8}$, and the bound is $\theta^{1/2} = 1.4 \cdot 10^{-4}$.
:::

::: answer chk:ept-hermitian
1. The eigenvalues of $A + E$ are $1.6 \pm 0.51$, that is $1.090$ and $2.110$. The moves $0.090$ and $0.110$ are below $\lVert E \rVert = 0.2$, and the sum of their squares is $0.020 \le \lVert E \rVert_F^{2} = 0.04$.
2. The entries are nonnegative, and each row and column of $W$ is a unit vector.
3. $\lvert \lambda - 2 \rvert \le 10^{-4} / 1 = 10^{-4}$.
:::

::: answer chk:ept-subspaces
1. $X^{\mathsf T} Y = \operatorname{diag}(1, 0)$, so the angles are 0 and $\pi / 2$.
2. By Weyl the eigenvalues of $A + E$ near 1 and 2 lie in $[0.9, 2.1]$, so $\delta = 7.9$ and the sine is at most $0.1 / 7.9 = 0.013$.
3. The perturbed eigenvalue lies in $[0.99, 1.01]$, so its gap $\delta$ to $1.001$ is at most $0.011$. So the bound is at least about 0.9 and says nothing.
:::

::: answer chk:ept-pseudospectra
1. The union of the open discs of radius $0.6$ about 0 and 1 (@prop:ept-normal-pseudospectra), which is connected.
2. $E = 10^{-16} e_{16} e_1^{\mathsf T}$, by @eq:ept-corner.
3. $z I - U^{*} A U = U^{*} (z I - A) U$ has the singular values of $z I - A$.
:::

::: answer chk:ept-field
1. The segment from 1 to $i$, and $\omega(A) = 1$.
2. The Hermitian part has rows $(0, 1)$ and $(1, 0)$, so $\omega(A) = 1$, and $\lVert e^{tA} \rVert = \lVert I + t A \rVert$ starts to grow with slope 1.
3. $\lVert \sum_k A^k / z^{k + 1} \rVert \le \sum_k \lVert A \rVert^{k} / \lvert z \rvert^{k + 1} = 1 / (\lvert z \rvert - \lVert A \rVert)$. So $\Lambda_\varepsilon(A)$ lies in the disc $\lvert z \rvert < \lVert A \rVert + \varepsilon$.
:::

## Exercises

::: solution exr:ept-kappa-2x2
1. For 1: $x = e_1$ and $y = (1, -c)$. For 2: $x = (c, 1)$ and $y = e_2$. In both cases $\lvert y^{*} x \rvert = 1$ and $\kappa = \sqrt{1 + c^{2}}$.
2. $J_2 x = 0$ gives $x = e_1$, and $y^{*} J_2 = 0$ gives $y = e_2$.
:::

::: solution exr:ept-field-diagonal
1. $x^{*} A x = \lvert x_1 \rvert^{2} + 2 \lvert x_2 \rvert^{2}$ with $\lvert x_1 \rvert^{2} + \lvert x_2 \rvert^{2} = 1$ takes every value in $[1, 2]$.
2. $\lvert x_1 \rvert^{2} + i \lvert x_2 \rvert^{2} - \lvert x_3 \rvert^{2}$ runs over the closed triangle with vertices 1, $i$ and $-1$.
:::

::: solution exr:ept-diagonal-pseudospectra
The union of the open discs of radius $\varepsilon$ about 0 and 1 (@prop:ept-normal-pseudospectra). It is connected exactly when $\varepsilon > 1/2$.
:::

::: solution exr:ept-dep-2x2
1. By @eq:ept-dep, $\operatorname{dep}(A)^{2} = 1 + c^{2} + 4 - 1 - 4 = c^{2}$. $J_n$ is its own Schur form with $\lVert N \rVert_F^{2} = n - 1$.
2. In $A A^{\mathsf T} = A^{\mathsf T} A$ the $(1, 1)$ entries give $q^{2} = r^{2}$, and the $(1, 2)$ entries give $(p - s)(r - q) = 0$. Conversely both kinds commute with their transposes.
:::

::: solution exr:ept-elliptical
1. The foci are 1 and 3, the semi-minor axis is $\operatorname{dep}(A) / 2 = 1$, and the semi-major axis is $\sqrt{1 + 1}$. So $(u - 2)^{2} / 2 + v^{2} \le 1$.
2. Both foci are 0 and the minor axis is 2. Directly, $x^{*} A x = 2 \bar{x}_1 x_2$ takes every value of modulus at most 1.
3. $r(A) \le \lVert A \rVert$ is clear. Write $A = H + i K$ with Hermitian $H$, $K$. Then $x^{*} H x = \operatorname{Re} x^{*} A x$, so $\lVert H \rVert \le r(A)$, and likewise $\lVert K \rVert \le r(A)$, so $\lVert A \rVert \le 2 r(A)$. In part 2, $\lVert A \rVert = 2$ and $r(A) = 1$.
:::

::: solution exr:ept-field-basic
$W(A)$ is the continuous image of the compact unit sphere. $x \mapsto U x$ maps the sphere onto itself, and $x^{*} (\alpha A + \beta I) x = \alpha x^{*} A x + \beta$. If $A = U \Lambda U^{*}$, then $x^{*} A x = \sum_i \lvert c_i \rvert^{2} \lambda_i$ with $c = U^{*} x$, and the weights $\lvert c_i \rvert^{2}$ run over all convex weights.
:::

::: solution exr:ept-nonnormal
1. $A + E$ has the eigenvalues $\pm \sqrt{t \delta}$, so the sum of the squared moves is $2 t \delta$, above $\lVert E \rVert_F^{2} = \delta^{2}$ when $2 t > \delta$.
2. $A x - \theta x = t \sin^{2} \varphi \, (\sin \varphi, -\cos \varphi)$. The ratio of $\lvert \theta \rvert$ to the residual is $\lvert \cot \varphi \rvert$, unbounded as $\varphi \to 0$.
:::

::: solution exr:ept-canonical-svd
$X^{\mathsf T} Y$ has rows $(1/2, 1/2)$ and $(1/2, -1/2)$, which is $1 / \sqrt{2}$ times an orthogonal matrix. Both angles are 45 degrees. Every unit vector of $\operatorname{span}(e_1, e_2)$ is a principal vector, for example $e_1$ with $(1, 0, 1, 0) / \sqrt{2}$.
:::

::: solution exr:ept-kato-temple-2x2
With $s = \sin \varphi$ and $c = \cos \varphi$, $\theta = 1 + 2 s^{2}$ and $r = (-2 s^{2} c, 2 c^{2} s)$, so $\lVert r \rVert = 2 s c = \sin 2 \varphi$. Then $\beta - \theta = 2 c^{2}$ and $\theta - \lVert r \rVert^{2} / (\beta - \theta) = 1 + 2 s^{2} - 2 s^{2} = 1$.
:::

::: solution exr:ept-wilkinson
The characteristic polynomial $z^{2} - 3 z + 2 - c e$ has the discriminant $1 + 4 c e$, which vanishes for $e = -1 / (4 c) = -0.0025$. The bound @eq:ept-wilkinson is about $\lVert A \rVert / c \approx 1$, 400 times larger.
:::

::: solution exr:ept-henrici-2x2
1. For $n = 2$ the proof gives $\delta^{2} \le \lVert E \rVert \delta + \nu \lVert E \rVert$. The positive root of the quadratic is at most $\lVert E \rVert + (\nu \lVert E \rVert)^{1/2}$.
2. $\theta = n \varepsilon$, so the bound is $n^{1/n} \varepsilon^{1/n}$, too large by the factor $n^{1/n} < 1.45$.
:::

::: solution exr:ept-davis-kahan-residual
With $S = X_2^{*} \hat{X}$, $X_2^{*} R = \Lambda_2 S - S M$. As in the proof of @thm:ept-davis-kahan, with $c = (a + b) / 2$ and $\rho = (b - a) / 2$, $\lVert (\Lambda_2 - c I) S \rVert \ge (\rho + \delta) \lVert S \rVert$ and $\lVert S (M - c I) \rVert \le \rho \lVert S \rVert$, since $M - c I$ is Hermitian with eigenvalues in $[-\rho, \rho]$. So $\delta \lVert S \rVert \le \lVert R \rVert$.
:::

::: solution exr:ept-pseudospectra-components
1. $\sigma_{\min}(z I - A)$ is continuous in $z$, and $\sigma_{\min}(z I - A) \ge \lvert z \rvert - \lVert A \rVert$.
2. $\bar{z} I - A^{*} = (z I - A)^{*}$.
3. Let $\Omega$ be a component with no eigenvalue. On its boundary $\lVert (z I - A)^{-1} \rVert \le 1 / \varepsilon$. The analytic function $u^{*} (z I - A)^{-1} v$ then has modulus at most $1 / \varepsilon$ on $\Omega$ by the maximum principle. The maximum over unit $u$, $v$ gives $\lVert (z I - A)^{-1} \rVert \le 1 / \varepsilon$ on $\Omega$, a contradiction.
:::

::: solution exr:ept-support
1. $\operatorname{Re}(e^{-i \phi} x^{*} A x) = x^{*} H_\phi x$, whose maximum over unit $x$ is $\lambda_1(H_\phi)$.
2. $W(A)$ lies in each half plane by part 1. A point outside the compact convex $W(A)$ is strictly separated from it by a line, and so lies outside one of the half planes.
:::

::: solution exr:ept-kreiss
1. For $r > 1$ the circle has length $2 \pi r$, and $\lVert (z I - A)^{-1} \rVert \le K(A) / (r - 1)$ on it. So $\lVert A^k \rVert \le r^{k + 1} K(A) / (r - 1)$. With $r = 1 + 1 / (k + 1)$ this is at most $e (k + 1) K(A)$.
2. Integrating by parts, $A^k = -\frac{1}{2 \pi i (k + 1)} \oint z^{k + 1} R'(z) \, dz$ with $R(z) = (z I - A)^{-1}$. For unit $u$ and $v$, $f = u^{*} R v$ is rational of degree $n$, and $\oint \lvert f' \rvert \lvert dz \rvert$ is the arc length of the image of the circle under $f$. Spijker's lemma bounds it by $2 \pi n$ times the largest modulus of the function on the circle [@spijker1991], here $K(A) / (r - 1)$. So $\lvert u^{*} A^k v \rvert \le n r^{k + 1} K(A) / ((k + 1)(r - 1)) \le e n K(A)$ for the same $r$.
:::

::: solution exr:ept-gershgorin
Let $F = V^{-1} E V$. Disc $i$ of $\Lambda + F$ lies in the disc of radius $\lVert F \rVert_\infty$ about $\lambda_i$. If these are disjoint, each holds exactly one eigenvalue by @thm:man-gershgorin. In $D^{-1} (\Lambda + F) D$ a large $d_i$ divides row $i$ off the diagonal by $d_i$ but multiplies column $i$ by $d_i$, so the other discs grow.
:::

::: solution exr:ept-convection
1. Here $a = -54.12$ below, $c = -13.12$ above and $d = 67.24$. Since $a c > 0$, $D = \operatorname{diag}((a / c)^{j / 2})$ makes $D^{-1} A D$ symmetric. The eigenvalues $d - 2 \sqrt{a c} \cos(k \pi / 41)$ run from $14.10$ to $120.38$.
2. At $z = 67.24$, $\sigma_{\min}(z I - A) \approx 2.5 \cdot 10^{-11}$, and at $67.24 + 20 i$ it is about $3 \cdot 10^{-5}$. So $\Lambda_{0.001}(A)$ reaches 20 units off the axis. The sets fill much of the ellipse traced by $d + a e^{i t} + c e^{-i t}$.
3. $\kappa(D) = 4.125^{19.5} \approx 10^{12}$. The matrix is far from normal, and its real eigenvalues say little about $A + E$.
:::

::: solution exr:ept-lean
The off-diagonal row sums are $1 < 4$ and $2 < 5$. The lemma reduces the claim to these, `fin_cases` splits the rows, and `simp` with `norm_num` evaluates the sums.

```lean
import Mathlib

theorem ept_nonsingular : (!![(4 : ℝ), 1; 2, 5]).det ≠ 0 := by
  apply det_ne_zero_of_sum_row_lt_diag
  intro k
  rw [Finset.sum_erase_eq_sub (Finset.mem_univ _)]
  fin_cases k <;> simp [Fin.sum_univ_two] <;> norm_num
```
:::
