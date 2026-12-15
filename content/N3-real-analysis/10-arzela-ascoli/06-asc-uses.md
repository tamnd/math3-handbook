---
title: Other uses
---

This section applies the Arzelà-Ascoli theorem in three other places. It finds the compact sets of the sequence space $c_0$, it proves that a curve of least length exists among Lipschitz curves, and it points to the normal families of complex analysis.

## Compact sets of sequence spaces

A sequence space can be a space of continuous functions on a compact set. Let
$$ K = \{ 0 \} \cup \{ 1/n : n \ge 1 \} , $$
a compact subset of $\mathbb{R}$. To a sequence $x \in c_0$ assign the function $f_x$ on $K$ with $f_x(1/n) = x_n$ and $f_x(0) = 0$. The function $f_x$ is continuous at the isolated points $1/n$, and it is continuous at $0$ because $x_n \to 0$. Conversely, each $f \in C(K)$ with $f(0) = 0$ comes from the sequence $x_n = f(1/n)$ in $c_0$. The map $x \mapsto f_x$ is linear and keeps the sup norm. So it identifies $c_0$ with the subspace $\{ f \in C(K) : f(0) = 0 \}$, which is closed in $C(K)$.

::: proposition prop:asc-c0-compact (Compact sets of $c_0$)
A set $A \subseteq c_0$ is relatively compact exactly when it is bounded and has uniformly small tails: for each $\varepsilon > 0$ there is an $N$ with $|x_n| < \varepsilon$ for all $n > N$ and all $x \in A$.
:::

::: proof
The subspace of $C(K)$ that corresponds to $c_0$ is closed, so a set of $c_0$ is relatively compact in $c_0$ exactly when its image is relatively compact in $C(K)$. By @thm:asc-arzela-ascoli this holds exactly when the image is bounded and equicontinuous. A point $1/n$ has a ball in $K$ that contains no other point of $K$, so each family is equicontinuous at $1/n$. At the point $0$, equicontinuity asks for each $\varepsilon > 0$ a $\delta > 0$ with $|f_x(t)| < \varepsilon$ for all $x \in A$ and all $t \in K$ with $t < \delta$. With $N \ge 1/\delta$, this says that $|x_n| < \varepsilon$ for all $n > N$ and all $x \in A$.
:::

Let $c_n \ge 0$ with $c_n \to 0$. The set of the $x \in c_0$ with $|x_n| \le c_n$ for each $n$ is closed, bounded by $\max c_n$, and its tails are smaller than $\sup_{n > N} c_n$. So it is compact. In $\ell^2$ the same set is compact only when $\sum c_n^2$ converges (@exr:cpt-l2-tails). The unit vectors $e_k$ of $c_0$ form a bounded set whose tails are not small, since $e_k$ has the entry $1$ at the place $k$. This matches @cor:nsp-compact-ball.

In $\ell^p$ with $1 \le p < \infty$ the same test holds with the tails measured by $\sum_{n > N} |x_n|^p$. A set $A \subseteq \ell^p$ is relatively compact exactly when it is bounded and for each $\varepsilon > 0$ there is an $N$ with $\sum_{n > N} |x_n|^p < \varepsilon^p$ for all $x \in A$. The proof by total boundedness is @exr:asc-lp-compact. The space $\ell^p$ is not a space $C(K)$, so this test does not follow from the Arzelà-Ascoli theorem. But the two proofs have the same plan: a finite net for the first $N$ entries and a uniform bound for the rest.

## A curve of least length

Let $\gamma \colon [0, 1] \to \mathbb{R}^n$ be continuous. Its [length]{.idx} is
$$ \ell(\gamma) = \sup \Big\{ \sum_{i = 1}^{m} |\gamma(t_i) - \gamma(t_{i-1})| : 0 = t_0 < t_1 < \dots < t_m = 1 \Big\} , $$ {#eq:asc-length}
with values in $[0, \infty]$. A curve with $|\gamma(s) - \gamma(t)| \le L |s - t|$ has $\ell(\gamma) \le L$, since each sum is at most $L \sum (t_i - t_{i-1})$. The length is not continuous for uniform convergence. The staircase from $(0, 0)$ to $(1, 1)$ with $m$ steps of size $1/m$ has length $2$, and the staircases converge uniformly to the diagonal of length $\sqrt2$ as $m \to \infty$. Length can drop in a uniform limit, but it cannot grow.

::: lemma lem:asc-length-lsc (Length is lower semicontinuous)
Let $\gamma_j$ and $\gamma$ be continuous curves $[0, 1] \to \mathbb{R}^n$ with $\gamma_j \to \gamma$ uniformly. Then $\ell(\gamma) \le \liminf_j \ell(\gamma_j)$.
:::

::: proof
Fix a partition $0 = t_0 < \dots < t_m = 1$. Each sum in @eq:asc-length depends continuously on the $m + 1$ points $\gamma(t_i)$, so
$$ \sum_{i = 1}^m |\gamma(t_i) - \gamma(t_{i-1})| = \lim_{j \to \infty} \sum_{i = 1}^m |\gamma_j(t_i) - \gamma_j(t_{i-1})| \le \liminf_{j \to \infty} \ell(\gamma_j) . $$
The supremum over all partitions gives the claim.
:::

::: theorem thm:asc-shortest-curve (A curve of least length)
Let $K \subseteq \mathbb{R}^n$ be compact, let $p, q \in K$ and $L > 0$. Let $\Gamma$ be the set of the curves $\gamma \colon [0, 1] \to K$ with $\gamma(0) = p$, $\gamma(1) = q$ and $|\gamma(s) - \gamma(t)| \le L |s - t|$ for all $s, t$. If $\Gamma$ is not empty, then some curve in $\Gamma$ has the least length among the curves in $\Gamma$.
:::

::: proof
Consider $\Gamma$ as a subset of $C([0, 1], \mathbb{R}^n)$ with the sup norm. It is bounded, since all values lie in the bounded set $K$. It is equicontinuous, with $\delta = \varepsilon/L$ for all its curves. It is closed: a uniform limit $\gamma$ of curves in $\Gamma$ has values in the closed set $K$, has the same end points, and satisfies the Lipschitz bound, since $|\gamma_j(s) - \gamma_j(t)| \le L|s - t|$ passes to the limit. By @thm:asc-arzela-ascoli with values in $\mathbb{R}^n$, the set $\Gamma$ is compact.

Let $\lambda = \inf_{\gamma \in \Gamma} \ell(\gamma)$, a number in $[0, L]$. Choose $\gamma_j \in \Gamma$ with $\ell(\gamma_j) \to \lambda$. A subsequence converges uniformly to some $\gamma \in \Gamma$, and @lem:asc-length-lsc gives $\ell(\gamma) \le \lambda$. So $\ell(\gamma) = \lambda$.
:::

The bound $L$ does not restrict the answer much. A curve of finite length $\ell$ can be traced again at constant speed, with the parameter proportional to the length of the arc. This gives a curve with the same image and the Lipschitz constant $\ell$. We do not prove this here. Let $L$ be at least the length of one curve from $p$ to $q$ in $K$. Then the theorem finds a curve of least length among all curves of finite length from $p$ to $q$ in $K$.

::: example ex:asc-shortest-curve (Around an obstacle)
Let $K$ be the square $[-1, 1]^2$ with the open disc of radius $\tfrac12$ about the origin removed, and let $p = (-1, -1)$ and $q = (1, 1)$. The segment from $p$ to $q$ passes through the disc, so it is not in $K$. A curve of least length exists by @thm:asc-shortest-curve. One can show that a shortest curve runs along a segment tangent to the circle, then along an arc of the circle, then along a second tangent segment. There are two such curves, one on each side of the disc, and the reflection $(x, y) \mapsto (y, x)$ exchanges them. So a curve of least length need not be unique.
:::

The proof does not tell how to find the shortest curve. It shows only that a minimizing sequence has a convergent subsequence. This is the [direct method]{.idx} of the calculus of variations: compactness from Arzelà-Ascoli, and lower semicontinuity of the quantity to minimize.

## Normal families

In complex analysis, a family of holomorphic functions on an open set $U \subseteq \mathbb{C}$ is a [normal family]{.idx} when each sequence in it has a subsequence that converges uniformly on each compact subset of $U$. Montel's theorem in N5 states that a family that is bounded on each compact subset of $U$ is normal. The Cauchy integral formula bounds the derivatives of the functions on a smaller compact set, so the family is equicontinuous there. Then the Arzelà-Ascoli theorem and a diagonal argument over an increasing sequence of compact sets give the subsequence. The Riemann mapping theorem in N5 finds a conformal map as the limit of such a subsequence, in the same way as the proof of @thm:asc-shortest-curve.

::: check chk:asc-uses
1. Is the set of the sequences $(1, \tfrac12, \dots, \tfrac1k, 0, 0, \dots)$ for $k \ge 1$ relatively compact in $c_0$? Is the set of the sequences $(0, \dots, 0, 1, 1, 0, \dots)$ with the two entries $1$ at the places $k$ and $k + 1$?
2. Find the length of the staircase with $m$ steps from $(0, 0)$ to $(1, 1)$, and the largest distance from a point of the staircase to the diagonal.
3. In @thm:asc-shortest-curve, where does the proof use that $K$ is closed?
:::
