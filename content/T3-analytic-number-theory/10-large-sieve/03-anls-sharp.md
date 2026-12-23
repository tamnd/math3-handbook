---
title: The sharp form
---

By @lem:anls-duality we need a bound for the sum of $\big|\sum_r b_r e(n\alpha_r)\big|^2$ over $M < n \le M + N$. We multiply out and sum over $n$ first. The terms with $r = s$ give $N \sum |b_r|^2$. This is the $N$ in the constant. The other terms are
$$ \sum_{r \ne s} b_r \overline{b_s} \sum_{n = M + 1}^{M + N} e(n(\alpha_r - \alpha_s)) , \qquad \sum_{n = M + 1}^{M + N} e(n\theta) = \frac{e((M + N + \frac12)\theta) - e((M + \frac12)\theta)}{2i \sin \pi\theta} . $$ {#eq:anls-geometric}
The formula on the right holds for $\theta \notin \mathbb Z$: multiply by $e(\frac\theta2) - e(-\frac\theta2) = 2i \sin \pi\theta$. For small $\theta$ the denominator is about $2\pi i \theta$, so we meet sums of $b_r \overline{b_s}$ divided by a difference.

## Forms with a difference below

Hilbert studied the form $\sum_{r \ne s} \frac{u_r \overline{u_s}}{r - s}$. The absolute values of the terms do not help: for $u_r = 1$ and $1 \le r \le R$ they have a sum of about $2R \log R$. But the sign changes with $r - s$, and the whole sum is at most $\pi \sum |u_r|^2$ in absolute value (@exr:anls-hilbert-classical). @fig:anls-hilbert shows the matrix for other points. Montgomery and Vaughan extended the bound to all well-spaced points [@montgomeryvaughan1974].

::: figure fig:anls-hilbert {fig=t3-anls-hilbert width=0.72}
The matrix $\frac1{\lambda_r - \lambda_s}$ for twelve points $\lambda_1 < \dots < \lambda_{12}$ with distances of at least 1. The area of a square is the size of the entry. Filled squares are positive and hollow squares are negative.
:::

::: theorem thm:anls-hilbert (Generalized Hilbert inequality)
Let $\lambda_1, \dots, \lambda_R$ be real numbers and $u_1, \dots, u_R$ complex numbers.

1. If $\delta > 0$ and $|\lambda_r - \lambda_s| \ge \delta$ for $r \ne s$, then
$$ \Big| \sum_{r \ne s} \frac{u_r \overline{u_s}}{\lambda_r - \lambda_s} \Big| \le \frac\pi\delta \sum_r |u_r|^2 . $$ {#eq:anls-hilbert}
2. If $\delta_r > 0$ and $|\lambda_r - \lambda_s| \ge \max(\delta_r, \delta_s)$ for $r \ne s$, then
$$ \Big| \sum_{r \ne s} \frac{u_r \overline{u_s}}{\lambda_r - \lambda_s} \Big| \le 2\pi \sum_r \frac{|u_r|^2}{\delta_r} . $$ {#eq:anls-hilbert-weighted}
:::

Both parts are the **generalized Hilbert inequality**. In part 2 a point in a thin region pays much and a point in an empty region pays little. The constant $\pi$ in part 1 is the best possible. In part 2 we prove $2\pi$. Montgomery and Vaughan prove $\frac{3\pi}2$ there [@montgomeryvaughan1974], and we do not need it.

::: proof
In part 1 put $\delta_r = \delta$ for all $r$. We treat both parts together and write $u_r = \sqrt{\delta_r} \, v_r$. The claim is that
$$ F(v) = \sum_{r \ne s} h_{rs} v_r \overline{v_s} , \qquad h_{rs} = \frac{i \sqrt{\delta_r \delta_s}}{\lambda_r - \lambda_s} , $$
satisfies $|F(v)| \le \pi \sum |v_r|^2$ in part 1, and the same with $2\pi$ in part 2.

*An eigenvector.* We have $h_{sr} = \overline{h_{rs}}$. So $F(v)$ is real, and it is a quadratic form in the $2R$ real and imaginary parts of the $v_r$. Let $\nu$ be the value of $F$ with the largest absolute value on the sphere $\sum |v_r|^2 = 1$. By @prop:rayleigh-quotient-extremum it is taken at an eigenvector $v$, and this means $\sum_{r \ne s} h_{rs} v_r = \nu v_s$ for every $s$. In terms of $u$ this is
$$ \sum_{r \ne s} \frac{u_r}{\lambda_r - \lambda_s} = -i\nu \, \frac{u_s}{\delta_s} \quad\text{for each } s . $$ {#eq:anls-eigenvector}

*The square of $\nu$.* From $\nu^2 = \sum_s |\nu v_s|^2$ and @eq:anls-eigenvector we get
$$ \nu^2 = \sum_s \delta_s \Big| \sum_{r \ne s} \frac{u_r}{\lambda_r - \lambda_s} \Big|^2 = \sum_s \delta_s \sum_{r, t \ne s} \frac{u_r \overline{u_t}}{(\lambda_r - \lambda_s)(\lambda_t - \lambda_s)} . $$
For $r \ne t$ we use the identity
$$ \frac1{(\lambda_r - \lambda_s)(\lambda_t - \lambda_s)} = \frac1{\lambda_r - \lambda_t} \Big( \frac1{\lambda_t - \lambda_s} - \frac1{\lambda_r - \lambda_s} \Big) . $$
Let $B_r = \sum_{s \ne r} \frac{\delta_s}{\lambda_r - \lambda_s}$. The sum over all $s$ other than $r$ and $t$ is
$$ \sum_{s \ne r, t} \delta_s \Big( \frac1{\lambda_t - \lambda_s} - \frac1{\lambda_r - \lambda_s} \Big) = B_t - B_r + \frac{\delta_r + \delta_t}{\lambda_r - \lambda_t} . $$
The parts with $B_t$ and $B_r$ cancel. Indeed, by @eq:anls-eigenvector,
$$ \sum_t B_t \overline{u_t} \sum_{r \ne t} \frac{u_r}{\lambda_r - \lambda_t} = -i\nu \sum_t \frac{B_t |u_t|^2}{\delta_t} , \qquad -\sum_r B_r u_r \sum_{t \ne r} \frac{\overline{u_t}}{\lambda_r - \lambda_t} = i\nu \sum_r \frac{B_r |u_r|^2}{\delta_r} . $$
There remains
$$ \nu^2 = \sum_r |u_r|^2 \sum_{s \ne r} \frac{\delta_s}{(\lambda_r - \lambda_s)^2} + \sum_{r \ne t} u_r \overline{u_t} \, \frac{\delta_r + \delta_t}{(\lambda_r - \lambda_t)^2} . $$ {#eq:anls-nu}

*Part 1.* Here all $\delta_r$ are $\delta$. With $|u_r u_t| \le \frac12(|u_r|^2 + |u_t|^2)$ the second sum in @eq:anls-nu is at most twice the first. On each side of $\lambda_r$ the $k$-th neighbour has a distance of at least $k\delta$, so
$$ \nu^2 \le 3\delta \sum_r |u_r|^2 \sum_{s \ne r} \frac1{(\lambda_r - \lambda_s)^2} \le 3\delta \sum_r |u_r|^2 \cdot 2 \sum_{k \ge 1} \frac1{k^2 \delta^2} = \frac{\pi^2}\delta \sum_r |u_r|^2 = \pi^2 \sum_r |v_r|^2 = \pi^2 . $$

*Part 2, two sums.* The open intervals $J_s$ of length $\delta_s$ around $\lambda_s$ are disjoint, because $|\lambda_r - \lambda_s| \ge \frac12(\delta_r + \delta_s)$. The function $x \mapsto (x - \lambda_r)^{-2}$ is convex on $J_s$ for $s \ne r$, so $\delta_s (\lambda_s - \lambda_r)^{-2}$ is at most its integral over $J_s$. The same is true for the exponent $-4$. The intervals $J_s$ stay outside $J_r$, and therefore
$$ \sum_{s \ne r} \frac{\delta_s}{(\lambda_s - \lambda_r)^2} \le 2 \int_{\delta_r/2}^\infty \frac{dx}{x^2} = \frac4{\delta_r} , \qquad \sum_{s \ne r} \frac{\delta_s}{(\lambda_s - \lambda_r)^4} \le 2 \int_{\delta_r/2}^\infty \frac{dx}{x^4} = \frac{16}{3\delta_r^3} . $$ {#eq:anls-two-sums}
So the first sum in @eq:anls-nu is at most $4 \sum_r |u_r|^2/\delta_r = 4$.

*Part 2, the second sum.* By symmetry it is at most $2W$ in absolute value, where
$$ W = \sum_{r \ne t} |v_r v_t| \, \frac{\delta_r^{3/2} \delta_t^{1/2}}{(\lambda_r - \lambda_t)^2} . $$
We sum over $t$ outside and use the inequality of Cauchy and Schwarz with $\sum_t |v_t|^2 = 1$:
$$ W^2 \le \sum_t \delta_t \Big( \sum_{r \ne t} \frac{|v_r| \, \delta_r^{3/2}}{(\lambda_r - \lambda_t)^2} \Big)^2 = \sum_{r, s} |v_r v_s| (\delta_r \delta_s)^{3/2} \sum_{t \ne r, s} \frac{\delta_t}{(\lambda_r - \lambda_t)^2 (\lambda_s - \lambda_t)^2} . $$
The terms with $r = s$ give at most $\frac{16}3$ by @eq:anls-two-sums. For $r \ne s$ put $D = |\lambda_r - \lambda_s|$, $x = |\lambda_r - \lambda_t|$ and $y = |\lambda_s - \lambda_t|$. Then $x + y \ge D$, so $\frac1{xy} \le \frac1D (\frac1x + \frac1y)$ and $\frac1{x^2 y^2} \le \frac2{D^2} (\frac1{x^2} + \frac1{y^2})$. With @eq:anls-two-sums the sum over $t$ is at most $\frac8{D^2} (\frac1{\delta_r} + \frac1{\delta_s})$. So the terms with $r \ne s$ give at most
$$ 8 \sum_{r \ne s} |v_r v_s| (\delta_r \delta_s)^{1/2} \, \frac{\delta_r + \delta_s}{(\lambda_r - \lambda_s)^2} = 16 W . $$
From $W^2 \le \frac{16}3 + 16W$ we get $W \le 8 + \sqrt{64 + \frac{16}3} < 17$. Hence $\nu^2 < 4 + 34 = 38 < (2\pi)^2$.
:::

## The constant $N + \frac1\delta$

::: theorem thm:anls-additive (Large sieve inequality)
Let $\alpha_1, \dots, \alpha_R$ be well-spaced points with the distance $\delta$, where $0 < \delta \le 1$ if $R = 1$. Then for all complex $a_n$
$$ \sum_{r = 1}^R |S(\alpha_r)|^2 \le \Big(N + \frac1\delta\Big) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$ {#eq:anls-additive}
:::

::: proof
For $R = 1$ this follows from @eq:anls-trivial. Let $R \ge 2$, so $\delta \le \frac12$.

*The sine in place of the difference.* We claim that for all complex $b_r$
$$ \Big| \sum_{r \ne s} \frac{b_r \overline{b_s}}{\sin \pi(\alpha_r - \alpha_s)} \Big| \le \frac1\delta \sum_r |b_r|^2 . $$ {#eq:anls-sine}
Let $K \ge 1$. Apply part 1 of @thm:anls-hilbert to the $RK$ numbers $\alpha_r + m$ with $1 \le m \le K$, which have distances of at least $\delta$, and to the coefficients $(-1)^m b_r$. Two numbers with the same $r$ and with $m \ne k$ give a term that changes its sign when we exchange $m$ and $k$, so these terms cancel. We divide by $K$ and get
$$ \Big| \sum_{r \ne s} b_r \overline{b_s} \sum_{|j| < K} \Big(1 - \frac{|j|}K\Big) \frac{(-1)^j}{\alpha_r - \alpha_s + j} \Big| \le \frac\pi\delta \sum_r |b_r|^2 . $$
The inner sum is the mean of the sums over $|j| \le J$ for $0 \le J < K$. For $x \notin \mathbb Z$ these sums have the limit $\frac\pi{\sin \pi x}$: use $\pi \cot \pi x = \lim_J \sum_{|j| \le J} \frac1{x + j}$ (@prop:ent-cotangent) and $\frac1{\sin \pi x} = \cot \frac{\pi x}2 - \cot \pi x$. The means have the same limit. Let $K \to \infty$ and divide by $\pi$.

*The dual form.* By @eq:anls-geometric the terms with $r \ne s$ are the difference of two sums as in @eq:anls-sine, divided by $2i$. One has $b_r e((M + N + \frac12)\alpha_r)$ in place of $b_r$, and the other has $b_r e((M + \frac12)\alpha_r)$. Each is at most $\frac1\delta \sum |b_r|^2$. So
$$ \sum_{n = M + 1}^{M + N} \Big| \sum_r b_r e(n\alpha_r) \Big|^2 \le N \sum_r |b_r|^2 + \frac12 \cdot \frac2\delta \sum_r |b_r|^2 . $$
Now @lem:anls-duality gives the claim.
:::

The constant $N + \frac1\delta - 1$ is also true. It follows from the theorem by a short trick (@exr:anls-minus-one). For some points it is the best one. Take the $R$ points $\frac rR$, so $\delta = \frac1R$, and $N = kR + 1$. Then the best constant is $(k + 1)R = N + \frac1\delta - 1$ (@exr:anls-random-points). For the $N$ points $\frac rN$ the best constant is only $N$ (@chk:anls-opening). In general it is never below $N$ (@exr:anls-lower).

## Fractions with bounded denominators

::: corollary cor:anls-farey (Large sieve inequality for fractions)
For every integer $Q \ge 1$ we have
$$ \sum_{q \le Q} {\sum_{a \bmod q}}^{\!\!*} \, \Big| S\Big(\frac aq\Big) \Big|^2 \le (N + Q^2) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$ {#eq:anls-farey}
:::

::: proof
For $Q = 1$ there is one point, and @eq:anls-trivial is enough. Let $Q \ge 2$, and let $\frac aq$ and $\frac{a'}{q'}$ be two different points. For an integer $k$ the number $\frac aq - \frac{a'}{q'} - k$ is not 0, and it is a multiple of $\frac1{qq'}$. If $q \ne q'$, then $qq' \le Q(Q - 1)$. If $q = q'$, then it is a multiple of $\frac1q$, and $q \le Q(Q - 1)$. So the points have the distance $\delta = \frac1{Q(Q - 1)}$, and @thm:anls-additive gives the constant $N + Q(Q - 1)$.
:::

The number of points is $\sum_{q \le Q} \varphi(q)$, which is about $\frac3{\pi^2} Q^2 = 0.304 Q^2$. For $Q = 10$ it is 32, and the least distance is $\frac1{90}$. So for $N = 100$ the corollary gives 200, and @thm:anls-additive with the improvement by 1 gives $100 + 90 - 1 = 189$.

::: check chk:anls-sharp
1. Write part 1 of @thm:anls-hilbert for $R = 2$. For which $u_1, u_2$ is the left side largest, and what is the best constant then?
2. Why does @thm:anls-hilbert have the constant $\frac\pi\delta$ and @eq:anls-sine the constant $\frac1\delta$?
3. What does @cor:anls-farey give for $N = 200$ and $Q = 20$?
:::
