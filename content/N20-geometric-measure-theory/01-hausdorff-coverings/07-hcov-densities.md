---
title: Densities
---

How large is the mass of a small ball compared with $r^s$? This section answers two questions. What does the quotient say about $\mathcal{H}^s$, and what does $\mathcal{H}^s$ say about the quotient?

## The definition

::: definition def:hcov-density (Density of a measure)
Let $\mu$ be a Radon measure on an open set $\Omega \subset \mathbb{R}^n$, let $s \ge 0$ and $x \in \Omega$. The *upper density* and the *lower density* of dimension $s$ of $\mu$ at $x$ are
$$ \Theta^{*s}(\mu, x) = \limsup_{r \to 0} \frac{\mu(\overline{B}(x, r))}{\omega_s r^s} , \qquad \Theta^s_*(\mu, x) = \liminf_{r \to 0} \frac{\mu(\overline{B}(x, r))}{\omega_s r^s} . $$ {#eq:hcov-density}
If they are equal, then the common value $\Theta^s(\mu, x)$ is the **density of a measure** at $x$.
:::

Open balls give the same numbers, as in @sec:hcov-differentiation, and both densities are Borel functions of $x$. For a Borel set $E \subset \mathbb{R}^n$ the measure $\mathcal{H}^s \llcorner E$ is defined by $(\mathcal{H}^s \llcorner E)(B) = \mathcal{H}^s(E \cap B)$. It is a Radon measure if $\mathcal{H}^s(E \cap K) < \infty$ for every compact $K$.

::: example ex:hcov-segment-density (A segment and a corner)
Let $E \subset \mathbb{R}^2$ be a segment and $\mu = \mathcal{H}^1 \llcorner E$. Here $\omega_1 r = 2r$. At an interior point a small ball cuts out a piece of length $2r$, so the density is $1$. At an end the piece has the length $r$, and the density is $\frac12$. Outside of $E$ it is $0$.

Now join a second segment at an end. The common point is a corner of the new curve, two pieces of length $r$ meet there, and the density is $1$ again for every angle. The density of dimension $1$ does not see corners. @fig:hcov-density shows the quotients for all $r$.
:::

::: figure fig:hcov-density {fig=n20-hcov-density width=0.95}
(a) The curve $E$ of a segment of length $2$ and a segment of length $1$, with three marked points: the end $a$, the interior point $b$ and the corner $c$. (b) The quotient $\mathcal{H}^1(E \cap \overline{B}(x, r)) / (2r)$ against $r$ for $x = a, b, c$. As $r$ goes to $0$ the values are $\frac12$, $1$ and $1$. For larger $r$ the quotient can be larger than $1$.
:::

## Comparison with Hausdorff measure

::: theorem thm:hcov-density-comparison (Comparison by densities)
Let $\mu$ be a Radon measure on $\Omega$, let $A \subset \Omega$ be a Borel set, $s \ge 0$ and $0 < t < \infty$.

1. If $\Theta^{*s}(\mu, x) \ge t$ for all $x \in A$, then $\mu(A) \ge t \, \mathcal{S}^s(A) \ge t \, \mathcal{H}^s(A)$.
2. If $\Theta^{*s}(\mu, x) \le t$ for all $x \in A$, then $\mu(A) \le 2^s t \, \mathcal{H}^s(A)$.
:::

::: proof
*Part 1.* Let $\mu(A) < \infty$, $0 < t' < t$ and $\delta, \varepsilon > 0$. Take an open set $U$ with $A \subset U \subset \Omega$ and $\mu(U) \le \mu(A) + \varepsilon$. Each $x \in A$ is the center of arbitrarily small balls with $\mu(\overline{B}(x, r)) \ge t' \omega_s r^s$. By @thm:hcov-fill-radon countably many disjoint balls $\overline{B}(x_j, r_j) \subset U$ of this kind with $2r_j \le \delta$ cover $A$ up to a set $Z$ with $\mu(Z) = 0$. So
$$ \mathcal{S}^s_\delta(A \setminus Z) \le \sum_j \omega_s r_j^s \le \frac{1}{t'} \sum_j \mu(\overline{B}(x_j, r_j)) \le \frac{\mu(A) + \varepsilon}{t'} . $$
The set $Z$ has measure $0$ for $\mu$, but we must show this for $\mathcal{S}^s$. Take an open set $V$ with $Z \subset V \subset \Omega$ and $\mu(V) \le \varepsilon$. Each $x \in Z$ is the center of an *open* ball $B(x, r) \subset V$ with $10r \le \delta$ and $\mu(B(x, r)) \ge t' \omega_s r^s$. By part 2 of @thm:ldiff-vitali-lemma there are countably many disjoint balls $B(z_i, \rho_i)$ among them such that the balls $B(z_i, 5\rho_i)$ cover $Z$. Hence
$$ \mathcal{S}^s_\delta(Z) \le \sum_i \omega_s (5\rho_i)^s \le \frac{5^s}{t'} \, \mu(V) \le \frac{5^s \varepsilon}{t'} . $$
Let $\varepsilon \to 0$, then $\delta \to 0$, then $t' \to t$. This gives $t \, \mathcal{S}^s(A) \le \mu(A)$, and @prop:hcov-spherical gives the rest.

*Part 2.* Let $\mathcal{H}^s(A) < \infty$, $t' > t$ and $\varepsilon > 0$. For $k \ge 1$ let $A_k$ be the set of the $x \in A$ whose distance to $\mathbb{R}^n \setminus \Omega$ is larger than $\frac1k$, with $\mu(\overline{B}(x, r)) \le t' \omega_s r^s$ for all $0 < r \le \frac1k$. The $A_k$ are Borel sets, they increase with $k$, and their union is $A$. Cover $A_k$ by sets $U_j$ of diameters $d_j \le \frac1k$ with
$$ \frac{\omega_s}{2^s} \sum_j d_j^s \le \mathcal{H}^s(A) + \varepsilon . $$
We can assume that each $U_j$ contains a point $x_j \in A_k$. If $d_j > 0$, then $U_j \subset \overline{B}(x_j, d_j)$, so
$$ \mu(A_k \cap U_j) \le t' \omega_s d_j^s = 2^s t' \cdot \frac{\omega_s}{2^s} d_j^s . $$ {#eq:hcov-two-to-s}
If $d_j = 0$, then $\mu(\{ x_j \}) \le t' \omega_s r^s$ for all small $r$, and this gives @eq:hcov-two-to-s again, also for $s = 0$. Add over $j$: $\mu(A_k) \le 2^s t' (\mathcal{H}^s(A) + \varepsilon)$. Let $\varepsilon \to 0$, $k \to \infty$ and $t' \to t$.
:::

The factor $2^s$ has the same source as in @prop:hcov-spherical: a set of diameter $d$ lies in a ball of radius $d$. @exr:hcov-cantor-densities works out both bounds for the Cantor set.

::: pitfall pit:hcov-density-zero (Density 0 does not give measure 0)
Let $\mu$ be Lebesgue measure on the line and $s = \frac12$. Then $\Theta^{*s}(\mu, x) = 0$ for every $x$, but $\mu$ is not $0$. Part 2 allows every $t > 0$, and it says only $\mu(A) \le 2^s t \cdot \infty$ for a set $A$ with $\mu(A) > 0$. If $A$ is a countable union of sets with finite $\mathcal{H}^s$ measure, then $\Theta^{*s}(\mu, x) = 0$ on $A$ does give $\mu(A) = 0$.
:::

::: corollary cor:hcov-density-bounds (Densities of a set)
Let $E \subset \mathbb{R}^n$ be a Borel set with $\mathcal{H}^s(E \cap K) < \infty$ for every compact $K$. Then
$$ 2^{-s} \le \Theta^{*s}(\mathcal{H}^s \llcorner E, x) \le 1 \quad \text{for } \mathcal{H}^s\text{-almost every } x \in E , $$ {#eq:hcov-density-bounds}
and $\Theta^s(\mathcal{H}^s \llcorner E, x) = 0$ for $\mathcal{H}^s$-almost every $x \in \mathbb{R}^n \setminus E$.
:::

::: proof
Let $\mu = \mathcal{H}^s \llcorner E$ and $t > 0$. For $A = \{ x \notin E : \Theta^{*s}(\mu, x) \ge t \}$ part 1 gives $t \, \mathcal{H}^s(A) \le \mu(A) = 0$. Take $t = \frac1k$ for all $k$. This is the last statement.

Let $t > 1$, and let $A$ be a bounded part of $\{ x \in E : \Theta^{*s}(\mu, x) \ge t \}$, cut out by a ball. Then $t \, \mathcal{H}^s(A) \le \mu(A) = \mathcal{H}^s(A) < \infty$, so $\mathcal{H}^s(A) = 0$. Let $0 < t < 2^{-s}$, and let $A$ be a bounded part of $\{ x \in E : \Theta^{*s}(\mu, x) \le t \}$. Part 2 gives $\mathcal{H}^s(A) = \mu(A) \le 2^s t \, \mathcal{H}^s(A)$ with $2^s t < 1$, so $\mathcal{H}^s(A) = 0$. Countably many values of $t$ and countably many balls are enough.
:::

For the lower density there is no such bound from below. Chapter 4 shows that the density is $1$ almost everywhere on a rectifiable set, and Chapter 5 asks what follows if the density exists.

## The density of the content

The corollary needs locally finite measure. For the content we can do without this and even without a Borel set. Chapter 11 uses this form to estimate the size of a singular set.

::: proposition prop:hcov-content-density (Density of the content)
Let $s > 0$ and let $A \subset \mathbb{R}^n$ be any set. Then for $\mathcal{H}^s$-almost every $x \in A$
$$ \limsup_{r \to 0} \frac{\mathcal{H}^s_\infty(A \cap \overline{B}(x, r))}{\omega_s r^s} \ge 2^{-s} . $$ {#eq:hcov-content-density}
:::

::: proof
Let $0 < t < 2^{-s}$ and $k \ge 1$. Let $E$ be the set of the $x \in A$ with $|x| < k$ and
$$ \mathcal{H}^s_\infty(A \cap \overline{B}(x, r)) \le t \, \omega_s r^s \qquad \text{for all } 0 < r \le \tfrac1k . $$
Each point of $A$ where @eq:hcov-content-density fails lies in such a set with $t = 2^{-s} (1 - \frac1m)$ for some $k$ and $m \ge 2$. So it is enough to show $\mathcal{H}^s(E) = 0$.

Let $0 < \delta \le \frac1k$ and $\varepsilon > 0$. The number $\mathcal{H}^s_\delta(E)$ is finite, since $E$ is bounded and finitely many small cubes cover it. Cover $E$ by nonempty sets $U_j \subset E$ with diameters $d_j \le \delta$ and $\omega_s 2^{-s} \sum_j d_j^s \le \mathcal{H}^s_\delta(E) + \varepsilon$. We claim that
$$ \mathcal{H}^s_\delta(U_j) \le 2^s t \cdot \omega_s 2^{-s} d_j^s . $$ {#eq:hcov-recover}
For $d_j = 0$ both sides are $0$, because $s > 0$. For $d_j > 0$ take $x_j \in U_j$. Then $U_j \subset A \cap \overline{B}(x_j, d_j)$, so $\mathcal{H}^s_\infty(U_j) \le t \, \omega_s d_j^s$. In a cover of $U_j$ we can replace each set by its part in $U_j$, which has a diameter of at most $d_j \le \delta$. So $\mathcal{H}^s_\delta(U_j) = \mathcal{H}^s_\infty(U_j)$, and the claim holds.

Add @eq:hcov-recover over $j$. Then $\mathcal{H}^s_\delta(E) \le 2^s t \, (\mathcal{H}^s_\delta(E) + \varepsilon)$, and with $\varepsilon \to 0$ also $\mathcal{H}^s_\delta(E) \le 2^s t \, \mathcal{H}^s_\delta(E)$. The factor $2^s t$ is less than $1$ and the number is finite, so $\mathcal{H}^s_\delta(E) = 0$. This holds for all small $\delta$.
:::

::: check chk:hcov-densities
1. Find $\Theta^1(\mathcal{H}^1 \llcorner E, 0)$ if $E$ consists of $m$ segments that begin at $0$ and have no other common point. Why does this not contradict @eq:hcov-density-bounds?
2. Let $\mu$ be Lebesgue measure on $\mathbb{R}^n$. Find $\Theta^s(\mu, x)$ for $s < n$, $s = n$ and $s > n$.
3. What does @thm:hcov-density-comparison say for $s = 0$?
:::
