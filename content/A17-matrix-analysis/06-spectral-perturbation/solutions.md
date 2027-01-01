---
title: Solutions
---

## Check yourself

::: answer chk:pert-opening
1. $N_2 + \varepsilon E = \begin{pmatrix} 0 & 1 \\ \varepsilon & 0 \end{pmatrix}$ has the characteristic polynomial $x^2 - \varepsilon$. So the eigenvalues are $\pm\sqrt\varepsilon = \pm 10^{-5}$.
2. The characteristic polynomial is $x^{10} - 10^{-20}$, so each eigenvalue has the absolute value $(10^{-20})^{1/10} = 10^{-2}$.
3. $Ne_1 = 0$ and $Ne_j = e_{j - 1}$ for $j \ge 2$. So $N^*N = \operatorname{diag}(0, 1, \dots, 1)$ and $NN^* = \operatorname{diag}(1, \dots, 1, 0)$. They are different, so $N$ is not normal.
:::

::: answer chk:pert-continuity
1. Pair $3$ with $2.9$ and the two zeros with $0.1$ and $-0.1$. All pairs have the length $0.1$. A pairing that pairs $3$ with $0.1$ or with $-0.1$ has a pair of length at least $2.9$. So $d(\alpha, \beta) = 0.1$.
2. Here $a_2 = 0$, $a_1 = -2$ and $a_0 = 5$, so $R = \max(1, 7) = 7$. Each root has $|z| \le 7$.
3. $A - B = \operatorname{diag}(-1, 1)$, so $\lVert A - B \rVert = 1$ by @eq:pert-diagonal-norm. The lists $(1, 2)$ and $(2, 1)$ are reorderings of each other, so $d(\Lambda(A), \Lambda(B)) = 0$.
:::

::: answer chk:pert-bauer-fike
1. For $n = 1$ we have $A = a$, $X = x \ne 0$ and $\kappa(X) = 1$. The only eigenvalue of $A + E$ is $a + e$, and the theorem says $|e| \le |e|$.
2. $A$ is normal, so each eigenvalue of $A + E$ lies in the union of the discs $|z - 1| \le 0.1$ and $|z - 2| \le 0.1$.
3. $\lVert 2X \rVert = 2\lVert X \rVert$ and $\lVert (2X)^{-1} \rVert = \frac12\lVert X^{-1} \rVert$, so $\kappa(2X) = \kappa(X)$. Also $(2X)^{-1}E(2X) = X^{-1}EX$.
:::

::: answer chk:pert-hoffman-wielandt
1. $\lVert A - B \rVert_F^2 = |1 - i|^2 + |i - 1|^2 = 4$. The best $\pi$ exchanges the two indices, and it gives the sum $0 \le 4$. The identity gives $|1 - i|^2 + |i - 1|^2 = 4 \le 4$, with equality.
2. The entry $(i, j)$ of $W^*W = I$ is the inner product of the columns $j$ and $i$. For $i = j$ it is the square of the length of column $i$, so this length is $1$. For the rows use $WW^* = I$ in the same way.
3. $W = \frac{1}{\sqrt 2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$.
:::

::: answer chk:pert-elsner
1. $\det M = 4 - 6 = -2$. The columns have the lengths $\sqrt{10}$ and $\sqrt{20}$, so the bound is $\sqrt{200} = 10\sqrt 2 \approx 14.1$, and $|\det M| = 2$ is below it.
2. All $\alpha_i$ are $0$ and $\lVert A \rVert = 0$. So the theorem says $|\mu| \le \lVert B \rVert^{1 - 1/n}\lVert B \rVert^{1/n} = \lVert B \rVert$. This is the same bound.
3. By Step 1 each eigenvalue of $A(t)$ lies in some disc $D_i$, so in some set $U_G$. By Step 2 two different sets $U_G$ and $U_H$ do not meet. So the eigenvalue lies in exactly one set $U_G$.
:::

::: answer chk:pert-sylvester
1. Write $X = (x_1, x_2)^{\mathsf T}$. The equation says $3x_1 - x_1 = 1$ and $4x_2 - x_2 = 1$, so $X = (1/2, 1/3)^{\mathsf T}$. Here $\lVert A^{-1} \rVert = 1/3 = 1/(r + \delta)$ and $\lVert B \rVert = 1 = r$. The operator norm of a column is its length, so $\delta\lVert X \rVert = 2\sqrt{1/4 + 1/9} = \sqrt{13}/3 \approx 1.20$, and $\lVert Y \rVert = \sqrt 2 \approx 1.41$.
2. $X = I$ gives $AI - IA = 0$. So the kernel of the map $X \mapsto AX - XA$ contains $I \ne 0$, and the map is not one to one.
3. Take $[a, b] = [1, 2]$. The condition $-1 \le 1 - \delta$ gives $\delta \le 2$, and $5 \ge 2 + \delta$ gives $\delta \le 3$. So $\delta = 2$. A larger interval $[a, b]$ gives a smaller $\delta$.
:::

::: answer chk:pert-davis-kahan
1. The unit vectors are $(1, 1, 0)^{\mathsf T}/\sqrt 2$ and $e_1$, and $\cos\theta = 1/\sqrt 2$. So $\theta = \pi/4$.
2. $P - Q = \operatorname{diag}(1, -1)$, so $\lVert P - Q \rVert = 1$. The angle has $\cos\theta = |e_2^*e_1| = 0$, so $\theta = \pi/2$ and $\sin\theta = 1$, as @eq:pert-angles says.
3. $\lambda_1 = 3$, and the other eigenvalues are $1$ and $0$, so $\delta = 2$. Then $\lVert H \rVert = 0.1 < 1 = \delta/2$, and $\sin\theta \le 0.1/1.9 \approx 0.053$.
:::

::: answer chk:pert-derivatives
1. $\lambda_1 = 3$ is simple with $u_1 = e_1$. By @eq:pert-hermitian-value the derivative is $e_1^*Ee_1 = 1$.
2. The characteristic polynomial is $z^2$, so $0$ is a double eigenvalue and not a simple one. The lemma does not apply.
3. The functions $\mu_1(s) = s$ and $\mu_2(s) = -s$ are eigenvalues and are differentiable. But $\lambda_1(A(s, 0)) = \max(s, -s) = |s|$, which is not differentiable at $s = 0$.
:::

## Exercises

::: solution exr:pert-matching-four
By @prop:jor-perturbation with $\varepsilon = 1$ and $\varepsilon = -1$, the characteristic polynomials are $x^4 - 1$ and $x^4 + 1$. So $\Lambda(A) = (1, i, -1, -i)$, and $\Lambda(B)$ is made of the numbers $e^{i(2k + 1)\pi/4}$ for $k = 0, 1, 2, 3$. For two points on the unit circle, $|e^{i\varphi} - e^{i\psi}|^2 = 2 - 2\cos(\varphi - \psi)$. Each difference of angles between a point of $\Lambda(A)$ and a point of $\Lambda(B)$ is an odd multiple of $\pi/4$, so its cosine is at most $\cos(\pi/4) = 1/\sqrt 2$. So each pair has the length at least $\sqrt{2 - \sqrt 2}$, and $d(\Lambda(A), \Lambda(B)) \ge \sqrt{2 - \sqrt 2}$. The pairing of $i^k$ with $e^{i\pi/4}i^k$ has all pairs of the length $\sqrt{2 - \sqrt 2}$. So $d(\Lambda(A), \Lambda(B)) = \sqrt{2 - \sqrt 2} \approx 0.765$. On the other side, $A - B = 2E$ and $\lVert A - B \rVert = 2$.
:::

::: solution exr:pert-bf-kappa
$Ae_1 = e_1$, and $A(1, 1)^{\mathsf T} = (2, 2)^{\mathsf T}$. So the columns $e_1$ and $(1, 1)^{\mathsf T}/\sqrt 2$ of $X$ are unit eigenvectors for $1$ and $2$. Next
$$ X^{\mathsf T}X = \begin{pmatrix} 1 & 1/\sqrt 2 \\ 1/\sqrt 2 & 1 \end{pmatrix} , $$
with the eigenvalues $1 \pm 1/\sqrt 2$. These are $\sigma_1^2$ and $\sigma_2^2$, and $\lVert X^{-1} \rVert = 1/\sigma_2$. So
$$ \kappa(X) = \frac{\sigma_1}{\sigma_2} = \Big(\frac{1 + 1/\sqrt 2}{1 - 1/\sqrt 2}\Big)^{1/2} = \Big(\frac{\sqrt 2 + 1}{\sqrt 2 - 1}\Big)^{1/2} = \Big(\frac{(\sqrt 2 + 1)^2}{2 - 1}\Big)^{1/2} = 1 + \sqrt 2 . $$
For $\lVert E \rVert = 0.01$ the theorem puts each eigenvalue of $A + E$ in the union of the two discs with the centers $1$ and $2$ and the radius $0.01(1 + \sqrt 2) \approx 0.0241$.
:::

::: solution exr:pert-triangular-derivative
$A_0e_1 = e_1$, so $x_0 = e_1$. For $y = (y_1, y_2)^{\mathsf T}$ we have $y^{\mathsf T}A_0 = (y_1, 2y_1 + 3y_2)$, and this equals $y^{\mathsf T}$ when $2y_1 + 2y_2 = 0$. So $y_0 = (1, -1)^{\mathsf T}$ is a left eigenvector, and $y_0^*x_0 = 1$. By @eq:pert-simple the derivative is
$$ \frac{y_0^*Ex_0}{y_0^*x_0} = (y_0^*e_2)(e_1^{\mathsf T}e_1) = -1 . $$
Check: $\det(\lambda I - A_0 - tE) = (\lambda - 1)(\lambda - 3) - 2t = \lambda^2 - 4\lambda + 3 - 2t$. The roots are $2 \pm \sqrt{1 + 2t}$, and the root near $1$ is $\lambda(t) = 2 - \sqrt{1 + 2t}$. Its derivative is $-1/\sqrt{1 + 2t}$, which is $-1$ at $t = 0$.
:::

::: solution exr:pert-hw-not-normal
$A - B = \begin{pmatrix} 0 & 0 \\ -t & 0 \end{pmatrix}$, so $\lVert A - B \rVert_F^2 = t^2$. The eigenvalues of $A$ are $0$ and $0$. The characteristic polynomial of $B$ is $\lambda^2 - t$, so the eigenvalues of $B$ are $\sqrt t$ and $-\sqrt t$. Each pairing gives $|0 - \sqrt t|^2 + |0 + \sqrt t|^2 = 2t$. The inequality $2t \le t^2$ fails exactly for $0 < t < 2$. The theorem asks for two normal matrices, and $A$ is not normal, since $A^*A = \operatorname{diag}(0, 1)$ and $AA^* = \operatorname{diag}(1, 0)$.
:::

::: solution exr:pert-residual
By the complex spectral theorem (@thm:spec-complex), $A = UDU^*$ with a unitary $U$ and $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Put $y = U^*x$, a unit vector, and $m = \min_j |\lambda_j - \mu|$. Then
$$ \lVert Ax - \mu x \rVert^2 = \lVert U(D - \mu I)y \rVert^2 = \sum_j |\lambda_j - \mu|^2|y_j|^2 \ge m^2\sum_j |y_j|^2 = m^2 . $$
For the matrix $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, $x = (1, 1)^{\mathsf T}/\sqrt 2$ and $\mu = 1$ we get $Ax - x = (0, -1)^{\mathsf T}/\sqrt 2$. This has the length $1/\sqrt 2$, but the only eigenvalue $0$ has the distance $1$ from $\mu$.
:::

::: solution exr:pert-rank-one
Let $M = uu^* - vv^*$. It is Hermitian, and its range lies in the span of $u$ and $v$, so its rank is at most $2$. A Hermitian matrix is unitarily similar to the diagonal matrix of its eigenvalues, so at most two of its eigenvalues are not $0$. Call two eigenvalues that include all nonzero ones $\mu_1$ and $\mu_2$. Then
$$ \mu_1 + \mu_2 = \operatorname{tr} M = u^*u - v^*v = 0 , $$
and, with $\operatorname{tr}(uu^*vv^*) = (v^*u)(u^*v) = |u^*v|^2$,
$$ \mu_1^2 + \mu_2^2 = \operatorname{tr} M^2 = 1 - 2|u^*v|^2 + 1 = 2\sin^2\theta . $$
So $\mu_2 = -\mu_1$ and $\mu_1^2 = \sin^2\theta$. The eigenvalues are $\sin\theta$, $-\sin\theta$ and $n - 2$ zeros. Hence $\lVert uu^* - vv^* \rVert = \sin\theta$, which is @eq:pert-angles for $P = uu^*$, $Q = vv^*$ and $k = 1$.
:::

::: solution exr:pert-exponent
1. The matrix $N + \varepsilon E$ maps $e_1$ to $\varepsilon e_n$ and $e_j$ to $e_{j - 1}$ for $j \ge 2$. So $\lVert (N + \varepsilon E)x \rVert^2 = \varepsilon^2|x_1|^2 + |x_2|^2 + \dots + |x_n|^2 \le \lVert x \rVert^2$, with equality for $x = e_2$. So $\lVert N + \varepsilon E \rVert = 1$, and $\varepsilon = 0$ gives $\lVert N \rVert = 1$. All eigenvalues of $N$ are $0$. By @prop:jor-perturbation all eigenvalues of $N + \varepsilon E$ have the absolute value $\varepsilon^{1/n}$. So every pair in every pairing has the length $\varepsilon^{1/n}$, and $d = \varepsilon^{1/n}$.
2. Suppose the bound holds for all such $A$ and $B$. For $A = N$ and $B = N + \varepsilon E$ it gives $\varepsilon^{1/n} \le C\varepsilon^p$, that is, $\varepsilon^{1/n - p} \le C$ for $0 < \varepsilon \le 1$. The exponent $1/n - p$ is negative, so $\varepsilon^{1/n - p} \to \infty$ as $\varepsilon \to 0$. This is a contradiction.
3. Here $\lVert A \rVert + \lVert B \rVert = 2$ and $\lVert A - B \rVert = \varepsilon$. So the bound of @thm:pert-elsner is $2^{1 - 1/n}\varepsilon^{1/n}$. Each eigenvalue $\mu$ of $B$ has the distance $|\mu| = \varepsilon^{1/n}$ from the eigenvalue $0$ of $A$. The ratio is $2^{1 - 1/n} < 2$.
:::

::: solution exr:pert-no-continuous-choice
Suppose that $\mu$ exists. The function $s$ is continuous, since it is a product of continuous functions. Also $s(\theta)^2 = \mu(e^{i\theta})^2e^{-i\theta} = e^{i\theta}e^{-i\theta} = 1$, so $s(\theta) \in \{1, -1\}$. Thus $s$ is a continuous real function. If it took both values, then @thm:intermediate-value would give a $\theta$ with $s(\theta) = 0$, which is not possible. So $s$ is constant. But $s(2\pi) = \mu(1)e^{-i\pi} = -\mu(1) = -s(0)$, and $s(0) \ne 0$. This is a contradiction.

The characteristic polynomial of $\begin{pmatrix} 0 & z \\ 1 & 0 \end{pmatrix}$ is $\lambda^2 - z$. So a continuous eigenvalue $\mu(z)$ on the disc would satisfy $\mu(z)^2 = z$, and no such function exists.
:::

::: solution exr:pert-hw-lidskii
Put $x = \lambda(A) - \lambda(B)$ and $y = \lambda(A - B)$. By @thm:shor-lidskii, $x \prec y$. The function $\varphi(t) = t^2$ is convex on $\mathbb{R}$, since $\varphi'' = 2 \ge 0$. By @cor:majz-convex-interval with $I = \mathbb{R}$,
$$ \sum_i \big(\lambda_i(A) - \lambda_i(B)\big)^2 \le \sum_j \lambda_j(A - B)^2 . $$
The matrix $Z = A - B$ is Hermitian, so $\lVert Z \rVert_F^2 = \operatorname{tr} Z^*Z = \operatorname{tr} Z^2$, and the eigenvalues of $Z^2$ are the numbers $\lambda_j(Z)^2$. So the right side is $\lVert A - B \rVert_F^2$. The left side is the sum in @eq:pert-hoffman-wielandt for the pairing of $\lambda(A)$ with $\lambda(B)$ in decreasing order.
:::

::: solution exr:pert-lean-simple-root
Mathlib has `Polynomial.rootMultiplicity_pos`, which says that for $p \ne 0$ the multiplicity of $a$ is positive exactly when $a$ is a root. It also has `Polynomial.one_lt_rootMultiplicity_iff_isRoot`, which says that for $p \ne 0$ the multiplicity is larger than $1$ exactly when $a$ is a root of $p$ and of $p'$. The rest is arithmetic of natural numbers, which `omega` does.

```lean
import Mathlib

open Polynomial

theorem pert_simple_root_iff (p : ℂ[X]) (a : ℂ) (hp : p ≠ 0) (ha : p.IsRoot a) :
    p.rootMultiplicity a = 1 ↔ (derivative p).eval a ≠ 0 := by
  have h0 : 0 < p.rootMultiplicity a := (rootMultiplicity_pos hp).2 ha
  have key := one_lt_rootMultiplicity_iff_isRoot (t := a) hp
  constructor
  · intro h1 hd
    have h2 : 1 < p.rootMultiplicity a := key.2 ⟨ha, hd⟩
    omega
  · intro hd
    by_contra h1
    have h2 : 1 < p.rootMultiplicity a := by omega
    exact hd (key.1 h2).2
```

This proof was checked with Lean 4 and Mathlib on our test machine.

The characteristic polynomial $\chi(z) = \det(zI - A)$ is monic, so $\chi \ne 0$. A simple eigenvalue $\lambda_0$ has the algebraic multiplicity $1$, that is, it is a root of $\chi$ of multiplicity $1$. By the theorem, $\chi'(\lambda_0) \ne 0$. So for the map $(A, z) \mapsto \det(zI - A)$ the derivative in $z$ at $(A_0, \lambda_0)$ is the multiplication by $\chi'(\lambda_0)$, which is invertible. The implicit function theorem of N3 then gives a second proof that the eigenvalue $\lambda(A)$ is a $C^1$ function near $A_0$.
:::

::: solution exr:pert-sylvester-alternate
$Y^{\mathsf T}Y = I$, so $Y$ is orthogonal and $\lVert Y \rVert = 1$. The four differences $\alpha_i - \beta_j$ are $0 - 1 = -1$, $0 - 3 = -3$, $2 - 1 = 1$ and $2 - 3 = -1$, so the separation is $1$. As in the proof of @prop:pert-sylvester-frobenius with $U = V = I$, the solution has $x_{ij} = y_{ij}/(\alpha_i - \beta_j)$:
$$ X = \begin{pmatrix} -c & s/3 \\ s & -c \end{pmatrix} , \qquad X^{\mathsf T}X = \begin{pmatrix} 1 & -4cs/3 \\ -4cs/3 & c^2 + s^2/9 \end{pmatrix} . $$
For $s^2 = 3/8$ and $c^2 = 5/8$, the trace of $X^{\mathsf T}X$ is $1 + 5/8 + 1/24 = 5/3$. Its determinant is
$$ \frac58 + \frac{1}{24} - \frac{16}{9} \cdot \frac{15}{64} = \frac23 - \frac{5}{12} = \frac14 . $$
So the eigenvalues are the roots of $\lambda^2 - \frac53\lambda + \frac14$, that is, $\frac32$ and $\frac16$. The matrix $X$ is real, so $\lVert X \rVert^2$ is the largest eigenvalue of $X^{\mathsf T}X$, and $\lVert X \rVert = \sqrt{3/2} \approx 1.22$.
:::

::: solution exr:pert-projection-derivative
1. For $t \in J_0$ the eigenvalue $\lambda_k(A(t))$ is simple. Its eigenspace has the dimension $1$, since a Hermitian matrix is unitarily similar to the diagonal matrix of its eigenvalues. The vector $x(t)$ lies in it, and $x(t) \ne 0$ since $u_k^*x(t) = 1$. So the eigenspace is the line through $x(t)$, and $x(t)x(t)^*/(x(t)^*x(t))$ is the orthogonal projection onto this line. The map $t \mapsto x(t)$ is $C^1$ and $x(t)^*x(t) > 0$, so each entry of $P(t)$ is a quotient of $C^1$ functions with a nonzero denominator.
2. By the product rule,
$$ P' = \frac{x'x^* + x x'^*}{x^*x} - \frac{xx^* \, (x^*x)'}{(x^*x)^2} . $$
At $t_0$ we have $x = u_k$ and $x^*x = 1$. Differentiate $u_k^*x(t) = 1$: this gives $u_k^*x'(t_0) = 0$. So $(x^*x)'(t_0) = x'(t_0)^*u_k + u_k^*x'(t_0) = 0$, and $P'(t_0) = wu_k^* + u_kw^*$ with $w = x'(t_0)$. If $w = 0$, both sides of the claim are $0$. Otherwise $M = wu_k^* + u_kw^*$ is Hermitian of rank at most $2$, with $\operatorname{tr} M = 2\operatorname{Re}(u_k^*w) = 0$ and
$$ \operatorname{tr} M^2 = (u_k^*w)^2 + \lVert w \rVert^2 + \lVert w \rVert^2 + (w^*u_k)^2 = 2\lVert w \rVert^2 . $$
As in @exr:pert-rank-one, the eigenvalues of $M$ are $\pm\lVert w \rVert$ and zeros. So $\lVert P'(t_0) \rVert = \lVert w \rVert$.
3. By @eq:pert-hermitian-vector and since $|\lambda_k - \lambda_j| \ge \delta$ for $j \ne k$,
$$ \lVert x'(t_0) \rVert^2 = \sum_{j \ne k} \frac{|u_j^*A'(t_0)u_k|^2}{(\lambda_k - \lambda_j)^2} \le \frac{1}{\delta^2}\sum_j |u_j^*A'(t_0)u_k|^2 = \frac{\lVert A'(t_0)u_k \rVert^2}{\delta^2} \le \frac{\lVert A'(t_0) \rVert^2}{\delta^2} . $$
The equality in the middle holds since $u_1, \dots, u_n$ is an orthonormal basis.
:::

::: solution exr:pert-second-derivative
By @prop:pert-hermitian-derivative there are an interval $J_0 \ni 0$ and a $C^1$ map $x$ on $J_0$ with $(A + tH)x(t) = \lambda(t)x(t)$, $u_k^*x(t) = 1$ and $x(0) = u_k$. Multiply the equation by $u_k^*$ on the left. Since $A$ is Hermitian, $u_k^*A = (Au_k)^* = \lambda_ku_k^*$, so
$$ \lambda_k \, u_k^*x(t) + t \, u_k^*Hx(t) = \lambda(t) \, u_k^*x(t) , \qquad \text{that is,} \qquad \lambda(t) = \lambda_k + t\,g(t) , $$
with $g(t) = u_k^*Hx(t)$. The function $g$ is $C^1$, so $\lambda'(t) = g(t) + tg'(t)$ on $J_0$. Then
$$ \frac{\lambda'(t) - \lambda'(0)}{t} = \frac{g(t) - g(0)}{t} + g'(t) \to 2g'(0) \qquad (t \to 0) , $$
since $g'$ is continuous. So $\lambda''(0) = 2u_k^*Hx'(0)$. By @eq:pert-hermitian-vector with $A'(0) = H$,
$$ \lambda''(0) = 2\sum_{j \ne k} \frac{(u_k^*Hu_j)(u_j^*Hu_k)}{\lambda_k - \lambda_j} = 2\sum_{j \ne k} \frac{|u_j^*Hu_k|^2}{\lambda_k - \lambda_j} , $$
since $u_k^*Hu_j$ is the complex conjugate of $u_j^*Hu_k$ for Hermitian $H$. For $k = 1$ all the denominators are positive, so $\lambda''(0) \ge 0$. For $k = n$ they are negative, so $\lambda''(0) \le 0$.
:::

::: solution exr:pert-different-ranks
An orthogonal projection has the norm at most $1$, since $\lVert Px \rVert^2 \le \lVert Px \rVert^2 + \lVert P'x \rVert^2 = \lVert x \rVert^2$. So $\lVert Q'P \rVert \le 1$ and $\lVert P'Q \rVert \le 1$, and part 1 of @prop:pert-angles gives $\lVert P - Q \rVert \le 1$. Since $\lVert P - Q \rVert = \lVert Q - P \rVert$, we may let $p = \operatorname{rank} P > q = \operatorname{rank} Q$. The range of $P$ has the dimension $p$, and the range of $Q'$ has the dimension $n - q$. Their sum of dimensions is larger than $n$, so the two subspaces share a unit vector $x$. Then $Q'Px = Q'x = x$, so $\lVert Q'P \rVert \ge 1$. By part 1 of @prop:pert-angles, $\lVert P - Q \rVert \ge 1$.
:::

::: solution exr:pert-residual-square
Let $u_1, \dots, u_n$ be orthonormal eigenvectors with $Au_j = \lambda_ju_j$, and write $x = \sum_j c_ju_j$ with $\sum_j |c_j|^2 = 1$. Then $\mu = \sum_j |c_j|^2\lambda_j$ is real, so
$$ \sum_j |c_j|^2(\lambda_j - \mu) = 0 , \qquad \lVert r \rVert^2 = \sum_j |c_j|^2(\lambda_j - \mu)^2 . $$
Let $S$ be the set of the $j$ with $\lambda_j = \lambda$, $w = \sum_{j \in S} |c_j|^2$, $d = |\lambda - \mu|$ and $R = \sum_{j \notin S} |c_j|^2(\lambda_j - \mu)^2$. So $\lVert r \rVert^2 = wd^2 + R$. For $j \notin S$ we have $|\lambda_j - \mu| \ge \delta$, and $d \le \delta$ since $\lambda$ is nearest to $\mu$. This gives two bounds for $R$:
$$ R \ge \delta\sum_{j \notin S} |c_j|^2|\lambda_j - \mu| \ge \delta\Big|\sum_{j \notin S} |c_j|^2(\lambda_j - \mu)\Big| = \delta\,|w(\lambda - \mu)| = \delta wd , \qquad R \ge \delta^2(1 - w) . $$
If $w(d + \delta) \ge \delta$, the first bound gives $\lVert r \rVert^2 \ge wd^2 + \delta wd = wd(d + \delta) \ge \delta d$. If $w(d + \delta) < \delta$, the second bound and $\delta^2 - d^2 \ge 0$ give
$$ \lVert r \rVert^2 \ge wd^2 + \delta^2(1 - w) = \delta^2 - w(\delta - d)(\delta + d) \ge \delta^2 - \delta(\delta - d) = \delta d . $$
In both cases $d \le \lVert r \rVert^2/\delta$.

For $A = \operatorname{diag}(1, -1)$ and $x = (\cos\varphi, \sin\varphi)^{\mathsf T}$ we get $\mu = \cos 2\varphi > 0$, so $\lambda = 1$ and $d = 1 - \cos 2\varphi = 2\sin^2\varphi$. Also $\delta = 1 + \cos 2\varphi = 2\cos^2\varphi$ and
$$ r = \big(\cos\varphi(1 - \cos 2\varphi), \, -\sin\varphi(1 + \cos 2\varphi)\big)^{\mathsf T} = (2\sin^2\varphi\cos\varphi, \, -2\sin\varphi\cos^2\varphi)^{\mathsf T} , $$
so $\lVert r \rVert^2 = 4\sin^2\varphi\cos^2\varphi$ and $\lVert r \rVert^2/\delta = 2\sin^2\varphi = d$. For small $\varphi$ the bound is of the order $\varphi^2$, while @exr:pert-residual gives only $d \le \lVert r \rVert$, of the order $\varphi$.
:::

::: solution exr:pert-tan-theta
Complete $u_1$ to an orthonormal basis $u_1, \dots, u_n$ of eigenvectors with $Au_j = \lambda_ju_j$. Multiply $u_1$ by a complex number of modulus $1$, so that $u_1^*x = \cos\theta$. Write $c = \cos\theta$ and $s = \sin\theta$. If $s = 0$, then $c = 1$ and the claim holds. Otherwise put $w = (x - cu_1)/s$. Then $u_1^*w = 0$ and $\lVert w \rVert^2 = (1 - c^2)/s^2 = 1$, so $x = cu_1 + sw$ with a unit vector $w$ in the span of $u_2, \dots, u_n$. Hence $\omega = w^*Aw \le \lambda_2$, and $Aw$ is orthogonal to $u_1$. The cross terms vanish, so
$$ \mu = c^2\lambda_1 + s^2\omega . $$
If $c = 0$, then $\mu = \omega \le \lambda_2$, which is false. So $c > 0$. Put $D = \lambda_1 - \omega > 0$. Then $\lambda_1 - \mu = s^2D$ and $\mu - \omega = c^2D$. Next, $r = c(\lambda_1 - \mu)u_1 + s(A - \mu I)w$, and the two terms are orthogonal. By Cauchy-Schwarz, $\lVert (A - \mu I)w \rVert \ge |w^*(A - \mu I)w| = |\omega - \mu| = c^2D$. So
$$ \lVert r \rVert^2 \ge c^2s^4D^2 + s^2c^4D^2 = c^2s^2D^2 . $$
Finally $D = (\mu - \omega)/c^2 \ge (\mu - \lambda_2)/c^2$, so $\lVert r \rVert \ge csD \ge (s/c)(\mu - \lambda_2)$. This is the claim.

For $A = \operatorname{diag}(1, 0)$ and $x = (\cos\varphi, \sin\varphi)^{\mathsf T}$ we have $\theta = \varphi$, $\mu = \cos^2\varphi > 0 = \lambda_2$, and $r = (\cos\varphi\sin^2\varphi, -\sin\varphi\cos^2\varphi)^{\mathsf T}$. So $\lVert r \rVert = \sin\varphi\cos\varphi$, and $\lVert r \rVert/(\mu - \lambda_2) = \tan\varphi$.
:::

::: solution exr:pert-matching-ordered
The identity pairing gives $d(a, b) \le \max_i |a_i - b_i|$. For the other inequality let $\pi$ be a best pairing. If $\pi$ is not the identity, there is an $i$ with $\pi(i) > \pi(i + 1)$. Put $j = i + 1$, $q = \pi(i)$ and $p = \pi(j)$. So $a_i \ge a_j$ and $b_p \ge b_q$. The old pairs are $(a_i, b_q)$ and $(a_j, b_p)$, and let $m$ be the larger one of their lengths. The new pairs are $(a_i, b_p)$ and $(a_j, b_q)$.

- If $a_i \ge b_p$, then $0 \le a_i - b_p \le a_i - b_q \le m$. If $a_i < b_p$, then $0 < b_p - a_i \le b_p - a_j \le m$.
- If $a_j \ge b_q$, then $0 \le a_j - b_q \le a_i - b_q \le m$. If $a_j < b_q$, then $0 < b_q - a_j \le b_p - a_j \le m$.

So the exchange gives a pairing that is again a best pairing. The exchange of two neighbors with $\pi(i) > \pi(i + 1)$ lowers the number of pairs $k < l$ with $\pi(k) > \pi(l)$ by $1$. After finitely many exchanges we reach the identity, which is therefore a best pairing. So $d(a, b) = \max_i |a_i - b_i|$. For Hermitian $A$ and $B$ the lists $\lambda(A)$ and $\lambda(B)$ are real and decreasing, so $d(\Lambda(A), \Lambda(B)) = \max_k |\lambda_k(A) - \lambda_k(B)|$.
:::

::: solution exr:pert-kernel
By @prop:pert-sylvester-frobenius the solution $X$ exists and is unique. Put $C_0 = 12\log 2/\pi$.

1. Let $\delta \ne 1$. The eigenvalues of $A/\delta$ and $B/\delta$ have the separation at least $1$, and $X$ solves $(A/\delta)X - X(B/\delta) = Y/\delta$. The case $\delta = 1$ gives $\lVert X \rVert_\Phi \le C_0\lVert Y/\delta \rVert_\Phi = C_0\lVert Y \rVert_\Phi/\delta$.

2. The formula $2\sin(x/2)\cos kx = \sin((k + \frac12)x) - \sin((k - \frac12)x)$ gives a telescoping sum:
$$ 2\sin(x/2)\Big(\frac12 + \sum_{k=1}^n \cos kx\Big) = \sin(x/2) + \sin((n + \tfrac12)x) - \sin(x/2) = \sin((n + \tfrac12)x) . $$
Divide by $2\sin(x/2) > 0$. Since $\int_0^\pi \cos kx \, dx = 0$ for $k \ge 1$, integration over $(0, \pi]$ gives
$$ \frac\pi2 = \int_0^\pi \frac{\sin((n + \frac12)x)}{2\sin(x/2)} \, dx = \int_0^\pi \frac{\sin((n + \frac12)x)}{x} \, dx + \int_0^\pi h(x)\sin((n + \tfrac12)x) \, dx . $$
We have $h(x) = \frac{x - 2\sin(x/2)}{2x\sin(x/2)}$. From $\sin y \le y$ we get $h \ge 0$. From $\sin y \ge y - y^3/6$ we get $x - 2\sin(x/2) \le x^3/24$, and $\sin(x/2) \ge x/\pi$. So $0 \le h(x) \le \frac{x^3/24}{2x^2/\pi} = \frac{\pi x}{48}$, and $h$ is continuous on $[0, \pi]$. The two inequalities for $\sin$ follow when we integrate $\cos y \le 1$ once and then twice more. The bound $\sin y \ge 2y/\pi$ holds since $\sin$ is concave on $[0, \pi/2]$ and so lies above its chord.

Now let $g$ be continuous on $[0, \pi]$, $M = \max|g|$ and $\varepsilon > 0$. The function $g$ is uniformly continuous, so there is an $N$ with $|g(x) - g(y)| < \varepsilon$ for $|x - y| \le \pi/N$. Let $x_l = l\pi/N$. On $[x_{l-1}, x_l]$ write $g = g(x_{l-1}) + (g - g(x_{l-1}))$, and use $|\int_{x_{l-1}}^{x_l} \sin(\lambda x) \, dx| = |\cos(\lambda x_{l-1}) - \cos(\lambda x_l)|/\lambda \le 2/\lambda$. This gives
$$ \Big|\int_0^\pi g(x)\sin(\lambda x) \, dx\Big| \le \frac{2NM}{\lambda} + \pi\varepsilon , $$
which is less than $(1 + \pi)\varepsilon$ for $\lambda > 2NM/\varepsilon$. Apply this to $g = h$. The substitution $v = (n + \frac12)x$ gives $\int_0^\pi \frac{\sin((n + 1/2)x)}{x} \, dx = \int_0^{(n + 1/2)\pi} \frac{\sin v}{v} \, dv \to D$. So $\pi/2 = D$. For $a > 0$ the substitution $v' = av$ gives $\int_0^b \frac{\sin(av)}{v} \, dv = \int_0^{ab} \frac{\sin v'}{v'} \, dv' \to \frac\pi2$. The integrand is odd in $a$, and it is $0$ for $a = 0$.

3. For $0 < \varepsilon < b$, three integrations by parts give
$$ \int_\varepsilon^b \frac{G}{u^4} \, du = \Big[-\frac{G}{3u^3} - \frac{G'}{6u^2} - \frac{G''}{6u}\Big]_\varepsilon^b + \frac16\int_\varepsilon^b \frac{G'''(u)}{u} \, du . $$
At $u = \varepsilon$ each term of the bracket is at most $C\varepsilon$ in absolute value. At $u = b$ the functions $G$, $G'$ and $G''$ are bounded, so the terms tend to $0$ as $b \to \infty$. Next $G''' = \sum_a c_aa^3\sin(au)$, so by step 2 the last integral tends to $\frac\pi2\sum_a c_aa^3\operatorname{sign}(a) = \frac\pi2\sum_a c_a|a|^3$. This gives the formula with the factor $\frac16 \cdot \frac\pi2 = \frac{\pi}{12}$.

For $G = \sin^4 u$ we have $|G| \le u^4$, $G' = 4\sin^3u\cos u$ and $G'' = 12\sin^2u\cos^2u - 4\sin^4u$, so the bounds hold with $C = 16$. The coefficients are $c_0 = 3/8$, $c_2 = -1/2$ and $c_4 = 1/8$, and $\sum_a c_a|a|^3 = -4 + 8 = 4$. So the integral is $4\pi/12 = \pi/3$. For $G = \sin^4u\cos(wu)$ each term of $G'$ has a factor $\sin^3u$, and each term of $G''$ has a factor $\sin^2u$. So the bounds hold. Since $\cos$ is even, we may let $w \ge 4$. The product formulas give
$$ \begin{aligned} \sin^4u\cos(wu) &= \frac18\Big(3\cos wu - 2\cos(w + 2)u - 2\cos(w - 2)u \\ &\qquad\quad + \frac12\cos(w + 4)u + \frac12\cos(w - 4)u\Big) . \end{aligned} $$
All five frequencies are $\ge 0$, and with $(w + 2)^3 + (w - 2)^3 = 2w^3 + 24w$ and $(w + 4)^3 + (w - 4)^3 = 2w^3 + 96w$,
$$ \sum_a c_a|a|^3 = \frac18\big(3w^3 - 2(2w^3 + 24w) + w^3 + 48w\big) = 0 . $$
For the last integral let $G = \sin^4u$ again. Two integrations by parts give
$$ \int_\varepsilon^b \frac{G}{u^3} \, du = \Big[-\frac{G}{2u^2} - \frac{G'}{2u}\Big]_\varepsilon^b + \frac12\int_\varepsilon^b \frac{G''(u)}{u} \, du , $$
and the bracket tends to $0$ as before. From the formula for $\sin^4u$ we get $G'' = 2\cos 2u - 2\cos 4u$. The substitutions $v = 2u$ and $v = 4u$ give
$$ \int_\varepsilon^b \frac{\cos 2u - \cos 4u}{u} \, du = \int_{2\varepsilon}^{4\varepsilon} \frac{\cos v}{v} \, dv - \int_{2b}^{4b} \frac{\cos v}{v} \, dv . $$
The last integral tends to $0$ as $b \to \infty$, since $\int_1^\infty \frac{\cos v}{v} \, dv$ converges by the method of @exr:tech-sin-over-x. The first one is $\log 2 + \int_{2\varepsilon}^{4\varepsilon} \frac{\cos v - 1}{v} \, dv$, and $|\cos v - 1| \le v^2/2$ makes the last term at most $4\varepsilon^2$. So $\int_0^\infty \frac{\sin^4u}{u^3} \, du = \frac12 \cdot 2\log 2 = \log 2$.

4. The function $k$ is even, continuous and $\ge 0$, and $k(t) \le 256c/t^4$. The substitution $t = 4u$ and step 3 give
$$ \int_{-\infty}^\infty k(t) \, dt = 8c\int_0^\infty \frac{\sin^4u}{u^4} \, du = \frac{8c\pi}{3} = 1 $$
and
$$ \int_{-\infty}^\infty k(t)\cos(st) \, dt = 8c\int_0^\infty \frac{\sin^4u\cos(4su)}{u^4} \, du = 0 $$
for $|4s| \ge 4$, that is, for $|s| \ge 1$.

5. $T$ is continuous and decreasing, $T' = -k$, $T(0) = \frac12$ since $k$ is even, and $0 \le T(t) \le 256c/(3t^3)$ for $t > 0$. Integration by parts gives $\int_0^R T(t) \, dt = RT(R) + \int_0^R tk(t) \, dt$, and $RT(R) \to 0$. With $t = 4u$ and step 3,
$$ \int_0^\infty T(t) \, dt = \int_0^\infty tk(t) \, dt = 16c\int_0^\infty \frac{\sin^4u}{u^3} \, du = 16c\log 2 . $$
The function $|f|$ is even, so $\int_{-\infty}^\infty |f| = 32c\log 2 = \frac{12\log 2}{\pi}$. The function $f$ is odd, so $f(t)\cos(st)$ is odd and $f(t)\sin(st)$ is even. For $s \ne 0$,
$$ \int_{-R}^R f(t)e^{-ist} \, dt = -2i\int_0^R iT(t)\sin(st) \, dt = 2\Big[-\frac{T(t)\cos(st)}{s}\Big]_0^R - \frac2s\int_0^R k(t)\cos(st) \, dt . $$
As $R \to \infty$ the bracket tends to $T(0)/s = \frac{1}{2s}$, and for $|s| \ge 1$ the last integral tends to $\frac12\int_{-\infty}^\infty k(t)\cos(st) \, dt = 0$. The function $f$ is integrable, so $\int_{-\infty}^\infty f(t)e^{-ist} \, dt = \frac1s$.

6. Since $p_i^*U(t) = e^{-it\alpha_i}p_i^*$ and $V(t)q_j = e^{it\beta_j}q_j$,
$$ p_i^*X_Rq_j = \int_{-R}^R f(t)e^{-it(\alpha_i - \beta_j)} \, dt \cdot p_i^*Yq_j \to \frac{p_i^*Yq_j}{\alpha_i - \beta_j} $$
by step 5 with $s = \alpha_i - \beta_j$, $|s| \ge 1$. On the other side $p_i^*A = \alpha_ip_i^*$ and $Bq_j = \beta_jq_j$, so $(\alpha_i - \beta_j)p_i^*Xq_j = p_i^*Yq_j$. Thus $p_i^*X_Rq_j \to p_i^*Xq_j$ for all $i$ and $j$. Since $X_R = \sum_{i, j} (p_i^*X_Rq_j)\,p_iq_j^*$, we get $X_R \to X$ entry by entry.

The entries of $f(t)U(t)YV(t)$ are bounded and continuous except at $t = 0$, so they are Riemann integrable on $[-R, R]$. Divide $[-R, R]$ into $N$ equal parts of the length $\Delta = 2R/N$, with points $t_l$ in them, and put $S_N = \sum_l f(t_l)U(t_l)YV(t_l)\Delta$. Then $S_N \to X_R$ entry by entry as $N \to \infty$. The matrices $U(t_l)$ and $V(t_l)$ are unitary, so $U(t_l)YV(t_l)$ has the same singular values as $Y$. The triangle inequality gives
$$ \lVert S_N \rVert_\Phi \le \sum_l |f(t_l)|\Delta \, \lVert Y \rVert_\Phi \to \lVert Y \rVert_\Phi\int_{-R}^R |f(t)| \, dt . $$
The function $\lVert \cdot \rVert_\Phi$ is a norm on $\mathbb{C}^{m \times n}$. By @prop:nsp-norms-equivalent it is continuous for the convergence entry by entry. So $\lVert X_R \rVert_\Phi \le C_0\lVert Y \rVert_\Phi$, and as $R \to \infty$ the same continuity gives $\lVert X \rVert_\Phi \le C_0\lVert Y \rVert_\Phi$. With step 1 this proves the claim.

The constant $C_0 \approx 2.648$ is larger than $\pi/2$. This exercise proves its bound in every unitarily invariant norm, while @thm:pert-sylvester-pi-half is stated here only for the operator norm.
:::
