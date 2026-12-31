---
title: Solutions
---

## Check yourself

::: answer chk:shor-opening
1. The trace is $6$ and the determinant is $5$. With the diagonal $(4, 2)$ we need $8 - s^2 = 5$, so $\begin{pmatrix} 4 & \sqrt 3 \\ \sqrt 3 & 2 \end{pmatrix}$ works. The diagonal $(6, 0)$ would need $0 - s^2 = 5$, which is impossible. Also $6 > 5 = \lambda_1$.
2. $A^* = A$ gives $a_{ii} = \overline{a_{ii}}$.
3. The conjugate is $\begin{pmatrix} -t & s \\ s & t \end{pmatrix}$, with the diagonal $(-t, t)$.
:::

::: answer chk:shor-schur
1. The totals are $4$ in all three cases. For $(5/2, 1, 1/2)$ the partial sums are $5/2 \le 3$ and $7/2 \le 4$, so yes. For $(5/2, 3/2, 0)$ they are $5/2 \le 3$ and $4 \le 4$, so yes. For $(7/2, 1/2, 0)$ we have $7/2 > 3$, so no.
2. Each entry of $U$ has the absolute value $1/\sqrt 2$, so all four entries of $(|u_{ij}|^2)$ are $1/2$.
3. $(|a_{11}|, |a_{22}|) = (1, 1)$. Then $1 \le \sqrt 2 + 1$ and $2 \le 2\sqrt 2$. The totals differ, so the order is weak and not full.
:::

::: answer chk:shor-horn
1. Here $x = (3, 2, 1)$ and $y = (4, 2, 0)$. The step has $j = 1$, $k = 3$ and $\delta = \min(4 - 3, 1 - 0) = 1$, and it gives $x$ at once. So one rotation is enough: $R_{13}(\theta)$ with $4\cos^2 \theta = 3$, that is $\theta = \pi/6$. It gives $\begin{pmatrix} 3 & 0 & \sqrt 3 \\ 0 & 2 & 0 \\ \sqrt 3 & 0 & 1 \end{pmatrix}$.
2. The entry is $\sum_i r_{ji}\lambda_ir_{ki}$. Only $i = j$ and $i = k$ contribute, with $\cos\theta \, \lambda_j \sin\theta$ and $(-\sin\theta)\lambda_k\cos\theta$.
3. The list $(1, 1/2, 1/2, 0)$ has entries in $[0, 1]$ and the sum $2$, so yes. The list $(1, 1, 1/2, -1/2)$ has a negative entry, so no.
:::

::: answer chk:shor-pinching
1. $\mathcal{C}(A) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 4 & 5 \\ 0 & 5 & 6 \end{pmatrix}$ and $W = \operatorname{diag}(1, -1, -1)$.
2. With $\omega = e^{2\pi i/3}$ the terms are $1$, $\omega$ and $\omega^2$. Their sum is $(\omega^3 - 1)/(\omega - 1) = 0$.
3. $\operatorname{diag}(2, 1, 0) = \frac23 \operatorname{diag}(3, 0, 0) + \frac13 P\operatorname{diag}(3, 0, 0)P^T$, where $P$ is the permutation matrix that exchanges $e_1$ and $e_2$.
:::

::: answer chk:shor-trace
1. $A^2 = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$ and $A^3 = \begin{pmatrix} 14 & 13 \\ 13 & 14 \end{pmatrix}$, with the trace $28 = 3^3 + 1^3$. The function $t^3$ is convex on $I = [0, \infty)$, and $A \in H_2(I)$. Part 1 says $2^3 + 2^3 = 16 \le 28$.
2. Part 2 of the theorem with $I = (0, \infty)$.
3. The eigenvalues are $(2 \pm \sqrt 2)/4$, about $0.854$ and $0.146$, so $S(A) \approx 0.42$. The diagonal is $(3/4, 1/4)$, and the bound is $-\frac34\log\frac34 - \frac14\log\frac14 \approx 0.56$.
:::

::: answer chk:shor-lidskii
1. $\lambda(A) - \lambda(B) = (3, 1) - (2, 0) = (1, 1)$, and $A - B = \begin{pmatrix} 2 & -1 \\ -1 & 0 \end{pmatrix}$ has the eigenvalues $1 \pm \sqrt 2$. For $k = 1$: $1 \le 1 + \sqrt 2$. For $k = 2$: $2 = 2$.
2. $C = \operatorname{diag}(2, 0)$ and $c = \lambda_1(C) = 2$. After the shift $A' = \operatorname{diag}(0, -2)$ and $C' = A' - B = \operatorname{diag}(0, -2)$, so $C'_+ = 0$ and $D = 0$. The inequality for $J = \{1\}$ reads $0 \le 0$, and for $J = \{2\}$ it reads $-2 \le 0$.
3. The interval $[\max(4 + 1, 0 + 3), 4 + 3] = [5, 7]$.
:::

::: answer chk:shor-missing
1. The total is $2$, and $\max(2 - 1, 0 + 1) = 1 \le \gamma_1 \le 3$. So $\gamma = (t, 2 - t)$ with $1 \le t \le 3$. In the proof $B(\theta) = \begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix}$, and $g(\theta) = 1 + \sqrt{2 + 2\cos 2\theta} = 1 + 2\cos\theta$. So $g(\theta) = 2$ at $\theta = \pi/3$.
2. The partial sums of $(1, 1, 1, 1)$ are $1, 2, 3, 4$, and those of $\alpha$ are $3, 4, 4, 4$. The list $(3, 1, 2, 2)$ sorted is $(3, 2, 2, 1)$, with the partial sums $3, 5, 7, 8$, and those of $\gamma$ are $3, 6, 7, 8$.
3. The exchange of $A$ and $B$ exchanges $\alpha$ and $\beta$ and keeps $\gamma$. So $\gamma - \alpha \prec \beta$ becomes $\gamma - \beta \prec \alpha$.
:::

## Exercises

::: solution exr:shor-three-three-zero
Yes. The partial sums $3, 6, 6$ are at most $4, 6, 6$, so $(3, 3, 0) \prec (4, 2, 0)$. The method takes one step with $j = 1$, $k = 2$ and $\delta = 1$. The rotation $R_{12}(\theta)$ with $4\cos^2\theta + 2\sin^2\theta = 3$ has $\theta = \pi/4$, and the entry $(1, 2)$ becomes $(4 - 2)\sin\theta\cos\theta = 1$. So
$$ \begin{pmatrix} 3 & 1 & 0 \\ 1 & 3 & 0 \\ 0 & 0 & 0 \end{pmatrix} $$
works. Its block $\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$ has the eigenvalues $4$ and $2$.
:::

::: solution exr:shor-two-by-two
A Hermitian matrix with the diagonal $(4, 4)$ is $\begin{pmatrix} 4 & b \\ \bar b & 4 \end{pmatrix}$. Its trace is $8$ and its determinant is $16 - |b|^2$, so its eigenvalues are $4 \pm |b|$. They are $7$ and $1$ exactly when $|b| = 3$. So the real matrices are $\begin{pmatrix} 4 & 3 \\ 3 & 4 \end{pmatrix}$ and $\begin{pmatrix} 4 & -3 \\ -3 & 4 \end{pmatrix}$, and the Hermitian ones have $b = 3e^{i\varphi}$ with $\varphi$ real.
:::

::: solution exr:shor-pinch-three
$\mathcal{C}(A) = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix} = \frac12 (A + WAW^*)$ with $W = \operatorname{diag}(1, 1, -1)$. The block $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ has the eigenvalues $3$ and $1$, so $\lambda(\mathcal{C}(A)) = (3, 2, 1)$. The matrix $A = I + \mathbf{1}\mathbf{1}^T$ has $\lambda(A) = (4, 1, 1)$. The partial sums $3, 5, 6$ are at most $4, 5, 6$.
:::

::: solution exr:shor-bounds-diag
The sums are $(3, 1, 0) + (2, 1, 0) = (5, 2, 0)$, $+ (2, 0, 1)$ gives $(5, 1, 1)$, $+ (1, 2, 0)$ gives $(4, 3, 0)$, $+ (1, 0, 2)$ gives $(4, 1, 2)$, $+ (0, 2, 1)$ gives $(3, 3, 1)$, and $+ (0, 1, 2)$ gives $(3, 2, 2)$. Sorted, the six spectra are
$$ (5, 2, 0), \quad (5, 1, 1), \quad (4, 3, 0), \quad (4, 2, 1), \quad (3, 3, 1), \quad (3, 2, 2) . $$
The bounds are $\lambda^\downarrow(A) + \lambda^\uparrow(B) = (3, 2, 2)$ and $\lambda^\downarrow(A) + \lambda^\downarrow(B) = (5, 2, 0)$. Each of the six lists has the total $7$. Its largest entry lies between $3$ and $5$, and its smallest entry lies between $0$ and $2$. For three entries this is $(3, 2, 2) \prec \gamma \prec (5, 2, 0)$. Both bounds occur, for the decreasing and for the increasing order of the entries of $B$.
:::

::: solution exr:shor-hadamard
Each $a_{ii} = e_i^*Ae_i$ is $\ge 0$. If $\det A = 0$, the inequality holds, since the right side is $\ge 0$. Otherwise all eigenvalues of $A$ are positive, and $a_{ii} \ge \lambda_n(A) > 0$ by @lem:wmin-rayleigh. The function $\varphi = -\log$ is convex on $I = (0, \infty)$, since $\varphi''(t) = 1/t^2 > 0$. By @thm:shor-schur the diagonal is majorized by $\lambda(A)$, and both lists lie in $I^n$. So @cor:majz-convex-interval gives $-\sum_i \log a_{ii} \le -\sum_i \log \lambda_i(A)$. Thus $\prod_i a_{ii} \ge \prod_i \lambda_i(A) = \det A$.
:::

::: solution exr:shor-diag-equals
If $A$ is diagonal, its diagonal entries are its eigenvalues. Conversely, let the diagonal be the list $\lambda(A)$ in some order. Then $\sum_i a_{ii}^2 = \sum_i \lambda_i(A)^2 = \operatorname{tr} A^2$, since $A^2$ has the eigenvalues $\lambda_i(A)^2$. Also $\operatorname{tr} A^2 = \operatorname{tr}(AA^*) = \sum_{i, j} |a_{ij}|^2$. So $\sum_{i \ne j} |a_{ij}|^2 = 0$, and $A$ is diagonal.
:::

::: solution exr:shor-unistochastic-three
1. Let $|u_{jl}|^2$ be the given entries. Then $u_{11} = u_{22} = 0$, and the other entries have the absolute value $1/\sqrt 2$. The inner product of rows $1$ and $2$ is $\overline{u_{11}}u_{21} + \overline{u_{12}}u_{22} + \overline{u_{13}}u_{23} = \overline{u_{13}}u_{23}$, of absolute value $1/2$. So $U$ is not unitary.
2. Each entry of $U$ has the absolute value $1/\sqrt 3$. The inner product of the columns $l$ and $m$ is $\frac13 \sum_{j = 0}^2 \omega^{j(m - l)}$. It is $1$ for $l = m$ and $0$ otherwise, by the sum of the powers of $\omega$ in @prop:shor-pinching. So $U$ is unitary, and $(|u_{jl}|^2) = \frac13 \mathbf{1}\mathbf{1}^T$.
3. Each entry of such a $Q$ is $\pm 1/\sqrt 3$. The inner product of two rows is $\frac13 (\pm 1 \pm 1 \pm 1)$. A sum of three odd numbers is odd, so it is not $0$, and the rows are not orthogonal.
:::

::: solution exr:shor-trace-exp
The function $e^t$ is convex on $I = \mathbb{R}$, and $H_n(\mathbb{R}) = H_n$. For $f(t) = e^t$ the matrix $f(A)$ is $e^A$, as in @sec:shor-trace-functions. Part 2 of @thm:shor-trace-convex gives the convexity, and part 1 gives $\sum_i e^{a_{ii}} \le \operatorname{tr} e^A$. Finally, @prop:jensen-finite with the weights $1/n$ gives $\frac1n \sum_i e^{\lambda_i(A)} \ge e^{\frac1n \sum_i \lambda_i(A)} = e^{(\operatorname{tr} A)/n}$.
:::

::: solution exr:shor-l1-bound
Put $x = \lambda(A) - \lambda(B)$ and $c = \lambda(A - B)$. By @thm:shor-lidskii, $x \prec c$. The function $|t|$ is convex, so part 5 of @thm:majz-hlp gives $\sum_i |x_i| \le \sum_i |c_i|$. For the Hermitian matrix $C = A - B = U\operatorname{diag}(c)U^*$ we have $C^*C = U\operatorname{diag}(c_1^2, \dots, c_n^2)U^*$. So the singular values of $C$ are the numbers $|c_i|$ in some order, and $\sum_i |c_i| = \sum_i \sigma_i(C)$.
:::

::: solution exr:shor-frames
Let $V$ be the $k \times n$ matrix with the columns $v_i$. Then $\sum_i v_iv_i^* = VV^*$.

Suppose that $VV^* = I_k$, and put $P = V^*V$, an $n \times n$ matrix. Then $P^* = P$ and $P^2 = V^*(VV^*)V = P$, so $P$ is an orthogonal projection. Its rank is $\operatorname{tr} P = \operatorname{tr}(VV^*) = k$, and its diagonal entries are $p_{ii} = v_i^*v_i = a_i^2$. By @cor:shor-projection, $0 \le a_i^2 \le 1$ and $\sum_i a_i^2 = k$.

Conversely, let $a_i \le 1$ and $\sum_i a_i^2 = k$. By @cor:shor-projection there is an orthogonal projection $P$ of rank $k$ on $\mathbb{C}^n$ with the diagonal $(a_1^2, \dots, a_n^2)$. Let $W$ be the $n \times k$ matrix whose columns are an orthonormal basis of the range of $P$. By @prop:orth-projection-formula, $P = WW^*$, and $W^*W = I_k$. Put $V = W^*$ and let $v_i$ be its columns. Then $VV^* = W^*W = I_k$, and $\|v_i\|^2 = (V^*V)_{ii} = p_{ii} = a_i^2$.
:::

::: solution exr:shor-lean-diagonal
Mathlib has `Matrix.IsHermitian.apply`, which says `star (A j i) = A i j`, and `Complex.conj_eq_iff_im`, which says that $\bar z = z$ exactly when the imaginary part of $z$ is $0$. For $j = i$ the first fact says $\overline{a_{ii}} = a_{ii}$.

```lean
import Mathlib.Analysis.Matrix.Hermitian

open Matrix

theorem diag_im_eq_zero {n : Type*} [Fintype n] (A : Matrix n n ℂ)
    (hA : A.IsHermitian) (i : n) : (A i i).im = 0 :=
  Complex.conj_eq_iff_im.mp (hA.apply i i)
```

This proof has not been checked with Lean yet.
:::

::: solution exr:shor-unitary-diagonal
Let $U$ be unitary. Its rows and its columns are unit vectors. Row $1$ gives $|u_{11}|^2 + |u_{12}|^2 = 1$, and column $2$ gives $|u_{12}|^2 + |u_{22}|^2 = 1$. So $|u_{22}| = |u_{11}|$, and both are at most $1$.

Conversely, let $|d_1| = |d_2| = r \le 1$. For numbers $a, b$ with $|a|^2 + |b|^2 = 1$ and a real $\varphi$, the matrix
$$ U = \begin{pmatrix} a & b \\ -e^{i\varphi}\bar b & e^{i\varphi}\bar a \end{pmatrix} $$
is unitary. Its columns are unit vectors, and their inner product is $\bar ab - e^{-i\varphi}b \, e^{i\varphi}\bar a = 0$. Take $a = d_1$ and $b = \sqrt{1 - r^2}$. If $r > 0$, choose $e^{i\varphi} = d_2/\overline{d_1}$, which has the absolute value $1$. Then $e^{i\varphi}\bar a = d_2$. If $r = 0$, any $\varphi$ gives the diagonal $(0, 0)$.
:::

::: solution exr:shor-rank-one-sum
Write $A = \alpha uu^*$ and $B = \beta vv^*$ with unit vectors $u, v$, and let $M$ be the $n \times 2$ matrix with the columns $\sqrt\alpha \, u$ and $\sqrt\beta \, v$. Then $A + B = MM^*$, and
$$ M^*M = \begin{pmatrix} \alpha & \sqrt{\alpha\beta}\,\langle u, v \rangle \\ \sqrt{\alpha\beta}\,\langle v, u \rangle & \beta \end{pmatrix} $$
has the trace $\alpha + \beta$ and the determinant $\alpha\beta(1 - c^2)$. Its eigenvalues are
$$ \gamma = \frac{\alpha + \beta + \sqrt{(\alpha - \beta)^2 + 4\alpha\beta c^2}}2 \quad \text{and} \quad \alpha + \beta - \gamma . $$

Now $A + B$ is positive semidefinite, and it is $0$ on the orthogonal complement of $u$ and $v$, which has the dimension at least $n - 2$. So at least $n - 2$ of its eigenvalues are $0$, and the other two, $\mu_1$ and $\mu_2$, are $\ge 0$. Since $\operatorname{tr}(XY) = \operatorname{tr}(YX)$,
$$ \mu_1 + \mu_2 = \operatorname{tr}(MM^*) = \operatorname{tr}(M^*M) , \qquad \mu_1^2 + \mu_2^2 = \operatorname{tr}(MM^*MM^*) = \operatorname{tr}(M^*MM^*M) . $$
So $\mu_1, \mu_2$ have the same sum and the same sum of squares as $\gamma, \alpha + \beta - \gamma$, hence the same product, and they are the same two numbers. Thus $\lambda(A + B) = (\gamma, \alpha + \beta - \gamma, 0, \dots, 0)$.

By the Cauchy-Schwarz inequality, $0 \le c \le 1$. The formula for $\gamma$ is increasing in $c$, with $\gamma = \alpha$ at $c = 0$ and $\gamma = \alpha + \beta$ at $c = 1$. So $\alpha \le \gamma \le \alpha + \beta$. Each $c \in [0, 1]$ occurs, for $u = e_1$ and $v = ce_1 + \sqrt{1 - c^2}\,e_2$, since $n \ge 2$. By continuity each $\gamma$ in $[\alpha, \alpha + \beta]$ occurs. The bounds also follow from @cor:shor-lidskii-bounds: the lower bound list is $(\alpha, 0, \dots, 0, \beta)$, whose largest entry is $\alpha$.
:::

::: solution exr:shor-equality
Write $\alpha = \lambda(A)$, $\beta = \lambda(B)$ and $C = A + B$. We use induction on $n$, and $n = 1$ is clear. Let $x$ be a unit eigenvector of $C$ for $\lambda_1(C) = \alpha_1 + \beta_1$. By @lem:wmin-rayleigh, $x^*Ax \le \alpha_1$ and $x^*Bx \le \beta_1$, and the two numbers add up to $x^*Cx = \alpha_1 + \beta_1$. So $x^*Ax = \alpha_1$ and $x^*Bx = \beta_1$.

The matrix $P = \alpha_1 I - A$ is positive semidefinite with $x^*Px = 0$. Write $P = \sum_i \mu_iw_iw_i^*$ with an orthonormal eigenbasis $w_i$ and $\mu_i \ge 0$. Then $0 = x^*Px = \sum_i \mu_i|w_i^*x|^2$, so $\mu_iw_i^*x = 0$ for each $i$, and $Px = \sum_i \mu_iw_i(w_i^*x) = 0$. Thus $Ax = \alpha_1x$, and in the same way $Bx = \beta_1x$.

Let $Q = (x, q_2, \dots, q_n)$ be unitary. For $w \perp x$ we have $x^*Aw = (Ax)^*w = \alpha_1x^*w = 0$, so $A$ maps $x^\perp$ into itself, and the same holds for $B$. Thus
$$ Q^*AQ = \begin{pmatrix} \alpha_1 & 0 \\ 0 & A' \end{pmatrix} , \qquad Q^*BQ = \begin{pmatrix} \beta_1 & 0 \\ 0 & B' \end{pmatrix} $$
with $A', B' \in H_{n - 1}$. The eigenvalues of $Q^*AQ$, with multiplicity, are $\alpha_1$ and those of $A'$. So $\lambda(A') = (\alpha_2, \dots, \alpha_n)$, also when $\alpha_1$ is repeated. In the same way $\lambda(B') = (\beta_2, \dots, \beta_n)$ and $\lambda(A' + B') = (\lambda_2(C), \dots, \lambda_n(C)) = \lambda(A') + \lambda(B')$. By induction there is an orthonormal basis $y_2, \dots, y_n$ of $\mathbb{C}^{n - 1}$ with $A'y_i = \alpha_iy_i$ and $B'y_i = \beta_iy_i$. Put $u_1 = x$ and $u_i = Q\begin{pmatrix} 0 \\ y_i \end{pmatrix}$ for $i \ge 2$. These vectors are orthonormal, and $Au_i = \alpha_iu_i$ and $Bu_i = \beta_iu_i$.

With $U = (u_1, \dots, u_n)$ we get $A = U\operatorname{diag}(\alpha)U^*$ and $B = U\operatorname{diag}(\beta)U^*$. Diagonal matrices commute, so $AB = BA$.
:::

::: solution exr:shor-horn-three
1. Let $x$ have the total $\lambda_1 + \lambda_2 + \lambda_3$. Then $x \prec \lambda$ means $\max_i x_i \le \lambda_1$ and that the sum of the two largest entries is at most $\lambda_1 + \lambda_2$. The sum of the two largest entries is the total minus the smallest entry. So the second condition says $\min_i x_i \ge \lambda_3$.
2. Write $\Lambda = \lambda_1 + \lambda_2 + \lambda_3$. The number $s$ lies between the entries $\lambda_1$ and $\lambda_2$ of $\operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$. By @lem:shor-rotation a rotation $R_{12}(\theta)$ gives a real symmetric matrix $A_1$ with the eigenvalues $\lambda$ and the diagonal $(s, \lambda_1 + \lambda_2 - s, \lambda_3)$. Now $t$ lies between the entries $\lambda_1 + \lambda_2 - s$ and $\lambda_3$ of $A_1$ at the places $2$ and $3$. A rotation $R_{23}(\phi)$ gives the diagonal $(s, t, \Lambda - s - t)$, and it keeps the entry $(1, 1)$ by the lemma.
3. The matrix $\operatorname{diag}(\lambda_2, \lambda_1, \lambda_3)$ has the eigenvalues $\lambda$. Here $s$ lies between $\lambda_2$ and $\lambda_3$, so $R_{13}(\theta)$ gives the diagonal $(s, \lambda_1, \lambda_2 + \lambda_3 - s)$. Then $t$ lies between $\lambda_1$ and $\lambda_2 + \lambda_3 - s$, and $R_{23}(\phi)$ gives $(s, t, \Lambda - s - t)$.
4. Let $x \in M$ and $s = x_1$, so $\lambda_3 \le s \le \lambda_1$ by part 1. If $s \ge \lambda_2$, then $x_2 \ge \lambda_3$ and $x_2 = \Lambda - s - x_3 \le \Lambda - s - \lambda_3 = \lambda_1 + \lambda_2 - s$, so $x$ is in the set of part 2. If $s \le \lambda_2$, then $x_2 \le \lambda_1$ and $x_2 = \Lambda - s - x_3 \ge \Lambda - s - \lambda_1 = \lambda_2 + \lambda_3 - s$, so $x$ is in the set of part 3. Thus $M \subseteq D$. By @thm:shor-schur, $D \subseteq M$. So $D = M$. By part 1, $M$ is the set of the solutions of linear inequalities and one linear equation, so it is convex.
:::
