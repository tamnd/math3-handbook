---
title: Connected sets of finite length
---

In dimension $1$ connectedness is a strong condition. A nonempty compact connected set is called a *continuum* here. A continuum of finite length has no purely unrectifiable part of positive length, and it is even one Lipschitz curve. Then we use this to minimize length.

::: lemma lem:rcfb-growth (Connected sets have length in each ball)
Let $E \subset \mathbb{R}^n$ be connected, let $x \in E$ and $r > 0$, and suppose that $E \not\subset B(x, r)$. Then $\mathcal{H}^1(E \cap \overline{B}(x, r)) \ge r$. If $E$ is also compact, then $\mathcal{H}^1(E) \ge \operatorname{diam} E$.
:::

::: proof
The function $u(y) = |y - x|$ has the Lipschitz constant $1$. The set $u(E)$ is an interval by @cor:mcon-ivt, and it contains $0$ and a number $\ge r$. So $[0, r] \subset u(E \cap \overline{B}(x, r))$, and @prop:haus-lipschitz gives the bound. For the last claim choose $x, y \in E$ with $|x - y| = \operatorname{diam} E$ and take $r = |x - y|$.
:::

## A curve through all points

::: lemma lem:rcfb-first-path (A first curve)
Let $E$ be a continuum with $0 < L = \mathcal{H}^1(E) < \infty$. Then there is a map $\gamma$ of $[0, 1]$ onto $E$ with the Lipschitz constant $8L$.
:::

::: proof
By @lem:rcfb-growth $\operatorname{diam} E \le L < \infty$, and $E$ has more than one point. Let $0 < \varepsilon < \operatorname{diam} E$. Choose points $x_1, \dots, x_N \in E$ with mutual distances of at least $\varepsilon$, as many as possible. Then every point of $E$ has a distance less than $\varepsilon$ from some $x_i$. No ball $B(x_i, r)$ with $r < \frac\varepsilon2$ contains $E$. By @lem:rcfb-growth, for $r \to \frac\varepsilon2$, the disjoint balls $B(x_i, \frac\varepsilon2)$ contain length $\ge \frac\varepsilon2$ of $E$ each. So $N \le \frac{2L}{\varepsilon}$.

Join $x_i$ and $x_j$ by an edge if $|x_i - x_j| < 2\varepsilon$. This graph is connected. Otherwise split the indices into two nonempty classes without an edge between them. The union of the sets $E \cap B(x_i, \varepsilon)$ over the one class and the same union over the other class are open in $E$, disjoint and cover $E$. This is impossible.

Take a spanning tree. A closed walk along the tree uses each of the $N - 1$ edges two times (@fig:rcfb-continua). Its length is less than $2(N - 1) \cdot 2\varepsilon < 8L$. Let $\gamma_\varepsilon \colon [0, 1] \to \mathbb{R}^n$ be this walk with constant speed. By the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli) a sequence of the $\gamma_\varepsilon$ with $\varepsilon \to 0$ converges uniformly to a map $\gamma$ with the constant $8L$. Points of $\gamma_\varepsilon([0, 1])$ have a distance of at most $\varepsilon$ from $E$, so $\gamma([0, 1]) \subset E$. Every point of $E$ has a distance less than $\varepsilon$ from $\gamma_\varepsilon([0, 1])$. So it lies in the compact set $\gamma([0, 1])$.
:::

::: figure fig:rcfb-continua {fig=n20-rcfb-continua width=0.6}
A tree and a closed path that runs along each edge two times, one time on each side. The path is as long as two copies of the tree. The arc that was added last is dashed. Its one end lies in the older part, and the path makes a detour along it.
:::

::: lemma lem:rcfb-arcs (Shortest arcs)
Let $E$ be a continuum with $\mathcal{H}^1(E) < \infty$ and let $x \ne y$ be points of $E$. Among the Lipschitz maps $\gamma \colon [0, 1] \to E$ with $\gamma(0) = x$ and $\gamma(1) = y$ there is one with the least Lipschitz constant $\ell$. It is injective, and $\mathcal{H}^1(\gamma(I)) = \ell |I|$ for every interval $I \subset [0, 1]$.
:::

::: proof
By @lem:rcfb-first-path there is such a map: take a part of the curve there. By @thm:asc-arzela-ascoli the infimum $\ell$ of the constants is attained by a map $\gamma$, and $\ell > 0$. Suppose that $\gamma(s) = \gamma(t)$ for some $s < t$. Leave out the interval $(s, t)$ and stretch the rest to $[0, 1]$. The new map has the constant $\ell (1 - t + s) < \ell$, a contradiction. So $\gamma$ is injective.

The length of the curve $\gamma$ is at most $\ell$. If it were smaller, then its parametrization with constant speed would have a smaller constant. So its length is $\ell$. The length of $\gamma$ on an interval $I$ is at most $\ell |I|$, and lengths add. So we have equality for each $I$. By part 1 of @prop:arco-surfaces the length of an injective Lipschitz curve is the measure $\mathcal{H}^1$ of its image.
:::

::: theorem thm:rcfb-continua (Continua of finite length)
Let $E \subset \mathbb{R}^n$ be a nonempty compact connected set with $L = \mathcal{H}^1(E) < \infty$. Then there is a map $\gamma$ of $[0, 1]$ onto $E$ with $\gamma(0) = \gamma(1)$ and with a Lipschitz constant of at most $2L$. In particular $E$ is $1$-rectifiable, and any two different points of $E$ are joined by an injective curve of finite length in $E$.
:::

::: proof
If $L = 0$, then $\operatorname{diam} E = 0$ and $\gamma$ is constant. Let $L > 0$. Let $E_1$ be the image of a shortest arc in $E$ between two different points. We add arcs one by one. Suppose that $E_k \subset E$ is a finite union of arcs and $E_k \ne E$. Let $y_k$ be a point of $E$ with the largest distance $\delta_k$ from $E_k$. Take a shortest arc in $E$ from $y_k$ to a point of $E_k$ and stop it at the first point $a_k$ in $E_k$. Let $\Gamma_k$ be the part from $y_k$ to $a_k$, and let $E_{k+1} = E_k \cup \Gamma_k$.

The arc $\Gamma_k$ meets $E_k$ only in the point $a_k$, so $\mathcal{H}^1(E_{k+1}) = \mathcal{H}^1(E_k) + \mathcal{H}^1(\Gamma_k)$. Also $\mathcal{H}^1(\Gamma_k) \ge |y_k - a_k| \ge \delta_k$. The sum of all these lengths is at most $L$. So $\delta_k \to 0$, or $E_k = E$ for some $k$.

There is a closed path $\gamma_k$ of $[0, 1]$ onto $E_k$ with constant speed and the length $2 \mathcal{H}^1(E_k)$. For $E_1$ go along the arc and back. If $\gamma_k$ is given, then stop at a time when it is at $a_k$, go along $\Gamma_k$ to $y_k$ and back, and continue. This adds $2 \mathcal{H}^1(\Gamma_k)$ to the length. Then change the parameter to constant speed.

All $\gamma_k$ have constants of at most $2L$. If $E_k = E$ for some $k$, we are done. Otherwise a subsequence converges uniformly to a closed path $\gamma$ in $E$ with a constant of at most $2L$. Each $x \in E$ has a distance of at most $\delta_k$ from $\gamma_k([0, 1])$, so $x \in \gamma([0, 1])$.
:::

The factor $2$ is sharp. Take a star of $k$ segments of the length $\frac1k$ with one common end, so that $L = 1$. A path through all $k$ tips needs at least the length $\frac2k$ between two tips. So its length and its constant are at least $2 - \frac2k$.

## Limits of continua

The length of a limit can be smaller than the limit of the lengths: zigzag paths of length $2$ converge to a segment of length $1$. It can also be larger, when the sets are not connected. The sets $\{ \frac1j, \frac2j, \dots, 1 \}$ have length $0$ and converge to $[0, 1]$ in the Hausdorff distance (@def:cmap-hausdorff-distance). For continua this second case is impossible.

::: lemma lem:rcfb-blaschke (Blaschke selection)
Let $X$ be a compact metric space. Every sequence of nonempty compact subsets of $X$ has a subsequence that converges in the Hausdorff distance to a nonempty compact set. If all sets of the sequence are connected, then so is the limit.
:::

::: proof
The space $\mathcal{K}(X)$ of the nonempty compact subsets with the Hausdorff distance is complete (@thm:cmap-hausdorff-complete). It is totally bounded: let $N$ be a finite set such that each point of $X$ has a distance of at most $\varepsilon$ from $N$. For $K \in \mathcal{K}(X)$ the set of all points of $N$ with a distance of at most $\varepsilon$ from $K$ has a Hausdorff distance of at most $\varepsilon$ from $K$. So the finitely many nonempty subsets of $N$ are enough. By @thm:cpt-sequential-equivalence the space $\mathcal{K}(X)$ is compact.

Let $K_j \to K$ with $K_j$ connected, and suppose that $K = A \cup B$ with disjoint nonempty compact sets $A$ and $B$. Let $3\delta$ be their distance. For large $j$ the set $K_j$ lies in the union of the open $\delta$-neighborhoods of $A$ and $B$. These are disjoint, and $K_j$ meets both. This is impossible.
:::

::: theorem thm:rcfb-golab (Gołąb's theorem)
Let $E_j \subset \mathbb{R}^n$ be nonempty compact connected sets that converge in the Hausdorff distance to a nonempty compact set $E$. Then $E$ is connected, and
$$ \mathcal{H}^1(E) \le \liminf_{j \to \infty} \mathcal{H}^1(E_j) . $$ {#eq:rcfb-golab}
:::

**Gołąb's theorem** needs a proof in three steps. The first step loses a factor $2$, and the tangent lines of $E$ win it back.

::: proof
All sets lie in one closed ball, so $E$ is connected by @lem:rcfb-blaschke. Let $\ell$ be the lower limit. We may assume that $\ell < \infty$ and $\operatorname{diam} E > 0$, and, for a subsequence, that $\mathcal{H}^1(E_j) \to \ell$. The measures $\mu_j = \mathcal{H}^1 \llcorner E_j$ are bounded. By @thm:hcov-weak-compactness we may assume that they converge weak-star to a Radon measure $\mu$. By @prop:hcov-weak-limits $\mu(\mathbb{R}^n) \le \ell$, and $\mu(\overline{B}(x, r)) \ge \limsup_j \mu_j(\overline{B}(x, r))$ for all closed balls.

*Step 1: $\mathcal{H}^1(E) \le 2\ell$.* Let $x \in E$ and $0 < s < r < \frac12 \operatorname{diam} E$. There are $x_j \in E_j$ with $x_j \to x$. For large $j$ the diameter of $E_j$ is larger than $2s$, so $E_j \not\subset B(x_j, s)$, and $\overline{B}(x_j, s) \subset \overline{B}(x, r)$. By @lem:rcfb-growth $\mu_j(\overline{B}(x, r)) \ge s$. Hence $\mu(\overline{B}(x, r)) \ge s$, and for $s \to r$ we get $\mu(\overline{B}(x, r)) \ge r$. So $\Theta^{*1}(\mu, x) \ge \frac12$ on $E$, and @thm:hcov-density-comparison gives $\frac12 \mathcal{H}^1(E) \le \mu(E) \le \ell$.

*Step 2: thin strips.* Now $E$ is a continuum of finite length. It is $1$-rectifiable by @thm:rcfb-continua, and so it has an approximate tangent line at almost every point. Let $x$ be such a point, let $T = T_xE$, let $e$ be a unit vector of $T$, and let $0 < \varepsilon < \frac14$. We claim that for all small $r$
$$ E \cap \overline{B}(x, 2r) \subset \{ y : |P_{T^\perp}(y - x)| \le \varepsilon r \} . $$ {#eq:rcfb-strip}
Suppose that there are $r_i \to 0$ and points $y_i \in E \cap \overline{B}(x, 2r_i)$ outside the strips. By @lem:rcfb-growth the ball $\overline{B}(y_i, \frac12 \varepsilon r_i)$ contains at least the length $\frac12 \varepsilon r_i$ of $E$. This ball lies in $x + r_i K$ for the compact set $K = \{ w : |w| \le 3, \ |P_{T^\perp} w| \ge \frac\varepsilon2 \}$. But $K \cap T$ is empty, and so $r_i^{-1} \mathcal{H}^1(E \cap (x + r_i K)) \to 0$ by @prop:hcov-weak-limits. This is a contradiction.

Also, for all small $r$ and all integers $i$ with $|i\varepsilon| \le 1 - \varepsilon$ the set $E$ meets the open ball $B(x + i\varepsilon r e, \varepsilon r)$. For the measures $\mathcal{H}^1 \llcorner \eta_{x,r}(E)$ converge to $\mathcal{H}^1 \llcorner T$, and $T$ has positive length in each ball $B(i\varepsilon e, \varepsilon)$.

*Step 3: the sets $E_j$ cross the ball.* Fix such an $r < \frac14 \operatorname{diam} E$. For large $j$ the following holds. The set $E_j$ is not contained in $\overline{B}(x, r)$. It meets the finitely many balls $B(x + i\varepsilon r e, \varepsilon r)$. And each $y \in E_j \cap \overline{B}(x, r)$ has $|P_{T^\perp}(y - x)| \le 2\varepsilon r$, because a point of $E$ lies within $\varepsilon r$ of $y$.

Let $p(y) = (y - x) \cdot e$, let $A = p(E_j \cap \overline{B}(x, r))$, a compact set, and let $\rho = \sqrt{1 - 4\varepsilon^2} \, r$. We claim that $(-\rho, \rho) \setminus A$ is empty or an interval. Suppose that $s < a < t$ with $a \in A$ and with $s, t \in (-\rho, \rho) \setminus A$. Consider the set
$$ S = \{ y \in E_j \cap \overline{B}(x, r) : s \le p(y) \le t \} = \{ y \in E_j \cap \overline{B}(x, r) : s < p(y) < t \} . $$
It is compact and nonempty. Each $y \in S$ satisfies $|y - x|^2 < \rho^2 + 4\varepsilon^2 r^2 = r^2$. So $S = \{ y \in E_j \cap B(x, r) : s < p(y) < t \}$ is also open in $E_j$. Since $E_j$ is connected, $S = E_j$. But $E_j \not\subset \overline{B}(x, r)$, a contradiction.

The missing interval has a length of at most $3\varepsilon r$. For a longer interval $(a, b) \subset (-r, r)$ the interval $(a + \varepsilon r, b - \varepsilon r)$ is longer than $\varepsilon r$ and contains some $i\varepsilon r$ with $|i\varepsilon| \le 1 - \varepsilon$. The set $E_j$ has a point in $B(x + i\varepsilon r e, \varepsilon r) \subset B(x, r)$, and its image under $p$ lies in $(a, b)$.

The map $p$ has the Lipschitz constant $1$. So $\mu_j(\overline{B}(x, r)) \ge |A| \ge 2\rho - 3\varepsilon r$ for large $j$, and
$$ \frac{\mu(\overline{B}(x, r))}{2r} \ge \sqrt{1 - 4\varepsilon^2} - \tfrac32 \varepsilon \qquad \text{for all small } r . $$
For $\varepsilon \to 0$ we get $\Theta_*^1(\mu, x) \ge 1$ at almost every $x \in E$. By @thm:hcov-density-comparison $\mathcal{H}^1(E) \le \mu(E) \le \ell$.
:::

::: corollary cor:rcfb-steiner (Shortest nets)
Let $p_1, \dots, p_k$ be points of $\mathbb{R}^n$. Among all compact connected sets that contain these points there is one with the least length $\mathcal{H}^1$.
:::

::: proof
The segments from $p_1$ to the other points form such a set of finite length, so the infimum $\ell$ of the lengths is finite. Take sets $E_j$ with $\mathcal{H}^1(E_j) \to \ell$ and $\mathcal{H}^1(E_j) \le \ell + 1$. By @lem:rcfb-growth all $E_j$ lie in $\overline{B}(p_1, \ell + 1)$. By @lem:rcfb-blaschke a subsequence converges to a compact connected set $E$. It contains the points $p_i$, and $\mathcal{H}^1(E) \le \ell$ by @thm:rcfb-golab. So $E$ is one of the sets in question, and its length is the least one.
:::

::: example ex:rcfb-square-net (The corners of a square)
Three sides of the unit square form a net with the length $3$. The two diagonals have the length $2\sqrt2 = 2.828\ldots$ together. A shorter net has two junctions, at the points $\big( \frac{1}{2\sqrt3}, \frac12 \big)$ and $\big( 1 - \frac{1}{2\sqrt3}, \frac12 \big)$. Each corner has the distance $\sqrt{\frac{1}{12} + \frac14} = \frac{1}{\sqrt3}$ from the closer junction. The junctions have the distance $1 - \frac{1}{\sqrt3}$. So the length is
$$ \frac{4}{\sqrt3} + 1 - \frac{1}{\sqrt3} = 1 + \sqrt3 = 2.732\ldots $$
At each junction three segments meet at angles of $120$ degrees. The corollary says that a shortest net exists. It does not say that this one is the shortest, and we do not prove that here.
:::

::: check chk:rcfb-continua
1. Which continuum of infinite length is not the image of $[0, 1]$ under any continuous map?
2. Where does the proof of @thm:rcfb-golab use that the $E_j$ are connected?
3. Let the $E_j$ have at most two connected parts each. Does @eq:rcfb-golab still hold?
:::
