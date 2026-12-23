---
title: The Banach-Alaoglu theorem
---

G1 promised in Section 9.4 that this volume proves the next theorem, the **Banach-Alaoglu theorem**, by Tychonoff's theorem. The proof places the closed unit ball of $X^*$ as a closed subset of a product of compact intervals, one interval for each vector of $X$.

::: theorem thm:wtop-alaoglu (Banach-Alaoglu theorem)
Let $X$ be a normed space. The closed unit ball $\overline{B}_{X^*}$ of the dual is compact in the weak-star topology.
:::

::: proof
For each $x \in X$ let $I_x = [-\lVert x \rVert, \lVert x \rVert]$, and let
$$ P = \prod_{x \in X} I_x , $$
with the product topology (@def:spq-product). A point $p$ of $P$ is a function on $X$ with $|p(x)| \le \lVert x \rVert$ for each $x$. Each $I_x$ is compact, so $P$ is compact by @thm:tych-tychonoff.

Step 1: the ball sits in $P$. Each $f \in \overline{B}_{X^*}$ has $|f(x)| \le \lVert x \rVert$, so $f$ is a point of $P$. Let $\iota$ be this inclusion of $\overline{B}_{X^*}$ in $P$. The weak-star topology is the initial topology of the maps $f \mapsto f(x)$, and the product topology is the initial topology of the projections $p \mapsto p(x)$. These maps agree on $\overline{B}_{X^*}$, so $\iota$ is a homeomorphism of $\overline{B}_{X^*}$, with the weak-star topology, onto its image $\iota(\overline{B}_{X^*})$, with the topology of a subspace of $P$.

Step 2: the image is closed. A point $p \in P$ lies in the image exactly when $p$ is linear, since then $|p(x)| \le \lVert x \rVert$ gives $p \in \overline{B}_{X^*}$. So the image is the intersection of the sets
$$ \{ p \in P : p(x + y) = p(x) + p(y) \} , \qquad \{ p \in P : p(t x) = t \, p(x) \} , $$
for all $x, y \in X$ and $t \in \mathbb{R}$. The projections $p \mapsto p(x)$ are continuous, so each of these sets is the set where two continuous maps to $\mathbb{R}$ agree, and it is closed.

Step 3: the image is compact. A closed subset of a compact space is compact (@thm:tcpt-closed-subset), so $\iota(\overline{B}_{X^*})$ is compact. Its homeomorphic image $\overline{B}_{X^*}$ is compact.
:::

::: lean thm:wtop-alaoglu
:::

For complex scalars the same proof works with the discs $\{ |z| \le \lVert x \rVert \}$ of $\mathbb{C}$ in place of the intervals. @fig:wtop-alaoglu shows step 1 for $X = \mathbb{R}^2$ with three vectors.

::: figure fig:wtop-alaoglu {fig=n7-wtop-alaoglu width=0.6}
The dual ball of the Euclidean plane, mapped by $f \mapsto (f(e_1), f(e_2), f(e_1 + e_2))$ into the product $[-1, 1] \times [-1, 1] \times [-\sqrt2, \sqrt2]$ of three intervals. The image is a flat elliptic disc. It lies in the plane $p_3 = p_1 + p_2$, one of the linear conditions of step 2.
:::

The theorem has a short form: each bounded weak-star closed subset of $X^*$ is weak-star compact. Such a set lies in a ball $r \overline{B}_{X^*}$, which is weak-star compact as the image of $\overline{B}_{X^*}$ under the weak-star homeomorphism $f \mapsto r f$. A closed subset of it is compact. So the Radon probability measures on a compact Hausdorff space $K$ form a weak-star compact subset of $C(K)^*$. They are the $\nu \in \overline{B}_{C(K)^*}$ with $\nu(1) = 1$ and $\nu(u) \ge 0$ for each $u \ge 0$, and these conditions define a weak-star closed set.

## Separable spaces and sequences

Compactness gives a convergent subnet of each net, by @thm:fil-compact-nets. It does not always give a convergent subsequence. On $\ell^\infty$, let $e_n^*(x) = x_n$, a functional of norm $1$. For any subsequence $(e_{n_k}^*)$, the sequence $x$ with $x_{n_k} = (-1)^k$ and the other terms $0$ gives $e_{n_k}^*(x) = (-1)^k$, which does not converge. So the sequence $(e_n^*)$ in the compact set $\overline{B}_{(\ell^\infty)^*}$ has no weak-star convergent subsequence. A countable dense set removes this problem.

::: proposition prop:wtop-sequential (Separable spaces)
Let $X$ be a separable normed space, and let $(x_k)$ be a dense sequence in $\overline{B}_X$.

1. The function $d(f, g) = \sum_k 2^{-k} |f(x_k) - g(x_k)|$ is a metric on $\overline{B}_{X^*}$, and its topology is the weak-star topology.
2. Each bounded sequence in $X^*$ has a weak-star convergent subsequence.
:::

::: lean prop:wtop-sequential
:::

@exr:wtop-sequential asks for the proof. Part 2 can also be proved directly by a diagonal argument. Let $(f_n)$ be bounded. The numbers $f_n(x_1)$ are bounded, so a subsequence converges at $x_1$. A subsequence of it converges at $x_2$, and so on. The diagonal sequence converges at each $x_k$, and a bound on the norms gives convergence at each $x \in X$.

The space $\ell^\infty$ is not separable (@prop:bsp-ellinfty-nonseparable), so the example above does not contradict the proposition.

## Invariant measures

Let $K$ be a compact metric space, and let $\tau \colon K \to K$ be continuous. A Radon probability measure $\mu$ on $K$ is invariant under $\tau$ if $\int u \circ \tau \, d\mu = \int u \, d\mu$ for each $u \in C(K)$. For a rotation of the circle, Lebesgue measure is invariant. For each continuous map, the next proposition finds an invariant measure as a weak-star limit.

::: proposition prop:wtop-invariant-measure (Invariant measures)
Let $K$ be a compact metric space, and let $\tau \colon K \to K$ be continuous. There is a Radon probability measure on $K$ that is invariant under $\tau$.
:::

::: proof
Take $x_0 \in K$, and let $\mu_n = \frac1n \sum_{j=0}^{n-1} \delta_{\tau^j x_0}$, the empirical measures of the orbit. Each $\mu_n$ is a positive functional with $\mu_n(1) = 1$, so it lies in $\overline{B}_{C(K)^*}$. The space $C(K)$ is separable by @cor:sw-separable. By @prop:wtop-sequential, a subsequence $\mu_{n_k}$ tends weak-star to some $\mu \in C(K)^*$. If $u \ge 0$, then $\mu(u) = \lim_k \mu_{n_k}(u) \ge 0$, and $\mu(1) = 1$. So $\mu$ is a positive functional, and it is a Radon probability measure by @thm:rmk-dual. For $u \in C(K)$ the sum telescopes:
$$ \Big| \int u \circ \tau \, d\mu_n - \int u \, d\mu_n \Big| = \frac1n \big| u(\tau^n x_0) - u(x_0) \big| \le \frac{2 \lVert u \rVert_\infty}{n} . $$
Along the subsequence the left side tends to $\big| \int u \circ \tau \, d\mu - \int u \, d\mu \big|$, and the right side tends to $0$.
:::

::: lean prop:wtop-invariant-measure
:::

For the rotation $\tau x = x + \theta$ modulo $1$ on $[0, 1)$, with the ends glued to a circle, the empirical measures can be computed. The next algorithm pairs them with the functions $\cos(2 \pi k x)$.

::: algorithm alg:wtop-empirical (Empirical measures of a rotation)
1. given $\theta$, a starting point $x_0$, the number $n$ of points and the largest frequency $m$
2. for $j = 0, \dots, n - 1$, let $x_{j+1} = x_j + \theta$ minus its integer part
3. for $k = 1, \dots, m$, return $c_k = \frac1n \sum_{j=0}^{n-1} \cos(2 \pi k x_j)$, the integral of $\cos(2 \pi k x)$ against $\mu_n$
:::

```go file=examples/N7/weak/weak.go region=empirical
c := make([]float64, m)
x := x0
for j := 0; j < n; j++ {
    for k := 1; k <= m; k++ {
        c[k-1] += math.Cos(2 * math.Pi * float64(k) * x)
    }
    x += theta
    x -= math.Floor(x)
}
for k := range c {
    c[k] /= float64(n)
}
```

For $x_0 = 0$ the sum is the real part of a geometric sum with the ratio $e^{2 \pi i k \theta}$. So
$$ |c_k| \le \frac{1}{n \, |\sin(\pi k \theta)|} $$ {#eq:wtop-geometric}
if $k \theta$ is not an integer. For an irrational $\theta$ each $c_k$ tends to $0 = \int_0^1 \cos(2 \pi k x) \, dx$. @exr:wtop-empirical-compute uses this to identify the weak-star limit.

::: check chk:wtop-alaoglu
1. Let $X = \mathbb{R}$. Describe $\overline{B}_{X^*}$ and the set $P$ of the proof of @thm:wtop-alaoglu for the vectors $x = 1$ and $x = 2$ only.
2. Is the closed unit ball of $\ell^1 = c_0^*$ compact in the weak-star topology? Is it compact in norm?
3. Let $\tau x = x^2$ on $K = [0, 1]$. Find two different invariant probability measures.
:::
