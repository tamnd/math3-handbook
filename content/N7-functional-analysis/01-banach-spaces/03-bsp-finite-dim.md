---
title: Finite dimension
---

In finite dimension the choice of norm does not matter much. N3 proved this, and this section collects the results, because the rest of the book uses them often.

All norms on a space of finite dimension are [[equivalent-norms|equivalent]] (@prop:nsp-norms-equivalent): for two norms there are constants $a, b > 0$ with $a \lVert x \rVert \le \lVert x \rVert' \le b \lVert x \rVert$. N2 proved this on $\mathbb{R}^n$. So a normed space of finite dimension is complete, a subspace of finite dimension of any normed space is closed, and each linear map from a space of finite dimension is bounded (@cor:nsp-finite-dim). On $\mathbb{R}^n$ the inequalities $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1 \le n \lVert x \rVert_\infty$ give the constants directly.

::: example ex:bsp-quadratics (Two norms on the quadratics)
Let $P_2$ be the space of the polynomials $p(x) = a_0 + a_1 x + a_2 x^2$, with the sup norm $\lVert p \rVert_\infty$ on $[0, 1]$ and the norm $N(p) = \max(|a_0|, |a_1|, |a_2|)$. The space has dimension $3$, so the two norms are equivalent. Here we find the best constants. For $x \in [0, 1]$, $|p(x)| \le |a_0| + |a_1| + |a_2| \le 3 N(p)$, and $p = 1 + x + x^2$ gives equality at $x = 1$. For the other direction, write the coefficients with the values at $0$, $\frac12$ and $1$:
$$ a_0 = p(0) , \qquad a_1 = -3 p(0) + 4 p(\tfrac12) - p(1) , \qquad a_2 = 2 p(0) - 4 p(\tfrac12) + 2 p(1) . $$
Each value is at most $\lVert p \rVert_\infty$ in absolute value, so $N(p) \le 8 \lVert p \rVert_\infty$. The polynomial $q(x) = 1 - 8 x (1 - x) = 1 - 8x + 8x^2$ has the values $1$, $-1$, $1$ at $0$, $\frac12$, $1$. Since $0 \le 8 x (1 - x) \le 2$ on $[0, 1]$, $\lVert q \rVert_\infty = 1$, while $N(q) = 8$. So
$$ \tfrac18 N(p) \le \lVert p \rVert_\infty \le 3 N(p) \quad \text{for all } p \in P_2 , $$
and neither constant can be improved. On the space of all polynomials, with $N(p)$ the largest absolute value of a coefficient, the two norms are not equivalent. The polynomial $(1 - x)^n$ has the sup norm $1$ on $[0, 1]$, and its largest coefficient $\binom{n}{\lfloor n/2 \rfloor}$ is at least $2^n/(n + 1)$, since the $n + 1$ coefficients $\binom{n}{k}$ add up to $2^n$.
:::

In infinite dimension each of these statements fails. On $c_{00}$ with the sup norm, the linear functional $f(x) = \sum_k k x_k$ has $f(e_k) = k$ and $\lVert e_k \rVert_\infty = 1$, so it is not bounded. The norms $\lVert \cdot \rVert_1$ and $\lVert \cdot \rVert_\infty$ on $c_{00}$ are not equivalent, since $x = e_1 + \dots + e_n$ has $\lVert x \rVert_1 = n$ and $\lVert x \rVert_\infty = 1$. And $c_{00}$ is a subspace of $c_0$ that is not closed.

## Riesz's lemma

Let $M$ be a closed subspace of $X$ with $M \ne X$, and let $0 < \theta < 1$. Riesz's lemma gives a unit vector $x$ at distance at least $\theta$ from $M$ (@thm:nsp-riesz-lemma). @fig:bsp-riesz-lemma shows the lemma in the plane with the norm $\lVert (a, b) \rVert_1 = |a| + |b|$ and the line $M$ through $(2, 1)$. The distance from $(a, b)$ to $M$ is the least value of $|a - 2t| + |b - t|$. This convex function of $t$ has its corners at $t = a/2$ and $t = b$, so the distance is $|a - 2b|/2$.

::: figure fig:bsp-riesz-lemma {fig=n7-bsp-riesz-lemma width=0.5}
The unit sphere of $\lVert (a, b) \rVert_1 = |a| + |b|$ and the line $M$ through $(2, 1)$. The shaded strip holds the points at distance less than $\theta = 0.9$ from $M$. The thick arcs of the sphere lie outside the strip. The unit vectors $x = (0, 1)$ and $-x$ have the distance $1$ from $M$.
:::

The thick arcs of the figure are the unit vectors that the lemma allows for $\theta = 0.9$. In finite dimension the unit sphere is compact, so a unit vector at distance exactly $1$ exists, as $x = (0, 1)$ shows. In infinite dimension the lemma gives the compact ball theorem: the closed unit ball is compact exactly when the dimension is finite (@cor:nsp-compact-ball). In $\ell^p$ with $p < \infty$ this is direct: $\lVert e_n - e_m \rVert_p = 2^{1/p}$ for $n \ne m$, so the unit vectors have no convergent subsequence.

::: example ex:bsp-hats-ball (Hats in $C[0, 1]$)
For $n \ge 1$ let $f_n$ be the function that is $0$ outside $[2^{-n}, 2^{1-n}]$, $1$ at the midpoint of this interval, and linear on each half. Each $f_n$ is a unit vector of $C[0, 1]$. For $n \ne m$ the two intervals meet at most in an end point, where both functions are $0$, so $\lVert f_n - f_m \rVert_\infty = 1$. No subsequence is a Cauchy sequence, so the closed unit ball of $C[0, 1]$ is not compact. At each point $x$, $f_n(x) = 0$ for all large $n$. So $f_n \to 0$ at each point, but not in norm.
:::

In infinite dimension the lemma can fail for $\theta = 1$, as the next example shows.

::: example ex:bsp-riesz-sharp (No unit vector at distance $1$)
Let $X = \{ f \in C[0, 1] : f(0) = 0 \}$ with the sup norm, and let $\varphi(f) = \int_0^1 f$. Then $|\varphi(f)| \le \lVert f \rVert_\infty$, so $\varphi$ is bounded, and its kernel $M$ is a closed subspace with $M \ne X$. The distance from $f \in X$ to $M$ is $|\varphi(f)|$.

1. For $m \in M$, $|\varphi(f)| = |\varphi(f - m)| \le \lVert f - m \rVert_\infty$.
2. Let $h_n(x) = \min(n x, 1)$. Then $h_n \in X$, $\lVert h_n \rVert_\infty = 1$ and $\varphi(h_n) = 1 - \frac1{2n}$. The function $m = f - (\varphi(f)/\varphi(h_n)) \, h_n$ lies in $M$, and $\lVert f - m \rVert_\infty = |\varphi(f)|/(1 - \frac1{2n})$. Let $n \to \infty$.

Now let $f \in X$ be a unit vector. Since $f(0) = 0$, there is an $\eta > 0$ with $|f| \le \frac12$ on $[0, \eta]$. So $|\varphi(f)| \le \int_0^1 |f| \le 1 - \frac{\eta}2 < 1$. Each unit vector of $X$ has a distance less than $1$ from $M$. For each $\theta < 1$, the unit vector $h_n$ with $1 - \frac1{2n} \ge \theta$ has a distance at least $\theta$, as the lemma says.
:::

## No countable Hamel basis

A [[hamel-basis|Hamel basis]] writes each vector as a finite linear combination in exactly one way. In a Banach space of infinite dimension, a Hamel basis is never countable (@exr:baire-hamel). The proof uses the Baire category theorem: if $e_1, e_2, \ldots$ were a Hamel basis, the space would be the countable union of the closed spans of $e_1, \dots, e_n$, and each span has an empty interior. So $c_{00}$, with its Hamel basis $(e_n)$, has no complete norm, and the useful bases of a Banach space are of another kind (@sec:bsp-bases).

::: check chk:bsp-finite-dim
1. Find the best constants $a$, $b$ with $a \lVert x \rVert_2 \le \lVert x \rVert_1 \le b \lVert x \rVert_2$ on $\mathbb{R}^n$.
2. In the plane with $\lVert \cdot \rVert_1$, find the distance from $(1, 1)$ to the line $M$ through $(2, 1)$.
3. Why does the proof that $c_{00}$ has no complete norm fail for $\ell^2$?
:::
