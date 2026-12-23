---
title: Purely unrectifiable sets
---

::: definition def:rcfb-unrectifiable (Purely unrectifiable set)
A measurable set $U \subset \mathbb{R}^n$ is a purely $m$-unrectifiable set, or a **purely unrectifiable set** of dimension $m$, if $\mathcal{H}^m(U \cap f(\mathbb{R}^m)) = 0$ for every Lipschitz map $f \colon \mathbb{R}^m \to \mathbb{R}^n$.
:::

Then $U$ meets every $m$-rectifiable set in a null set. A set is both $m$-rectifiable and purely $m$-unrectifiable if and only if it is a null set.

::: theorem thm:rcfb-decomposition (Decomposition)
Let $E \subset \mathbb{R}^n$ be measurable, and let $\mathcal{H}^m \llcorner E$ be σ-finite. Then $E$ is a disjoint union $E = R \cup U$ of an $m$-rectifiable set $R$ and a purely $m$-unrectifiable set $U$. If $E = R' \cup U'$ is another such union, then $R$ and $R'$ differ by a set of measure $\mathcal{H}^m$ zero, and so do $U$ and $U'$.
:::

::: proof
Let $E = \bigcup_i E_i$ with $\mathcal{H}^m(E_i) < \infty$. The measure $\nu(A) = \sum_i 2^{-i} (1 + \mathcal{H}^m(E_i))^{-1} \mathcal{H}^m(A \cap E_i)$ is finite, and it has the same null sets as $\mathcal{H}^m \llcorner E$. Let $s$ be the supremum of $\nu(N)$ over all countable unions $N$ of sets $f(\mathbb{R}^m)$ with $f$ Lipschitz. Each $f(\mathbb{R}^m)$ is a countable union of compact sets, so $N$ is a Borel set. Choose $N_j$ with $\nu(N_j) \to s$. The union $N = \bigcup_j N_j$ is allowed too, so $\nu(N) = s$.

Let $R = E \cap N$ and $U = E \setminus N$. If $\mathcal{H}^m(U \cap f(\mathbb{R}^m)) > 0$ for some Lipschitz map $f$, then $\nu(N \cup f(\mathbb{R}^m)) > s$, a contradiction. For the uniqueness, $R \cap U'$ and $R' \cap U$ are null sets, since each is the intersection of a rectifiable and a purely unrectifiable set.
:::

What do tangents say about $U$? If $\mathcal{H}^m(U \cap K) < \infty$ for all compact $K$, then $U$ has an approximate tangent plane at almost none of its points. For Step 2 in the proof of @thm:rcfb-measure, with $\mu = \mathcal{H}^m \llcorner U$, puts the set of all $x \in U$ with an approximate tangent plane on countably many Lipschitz graphs. Each of these graphs meets $U$ in a null set.

## Products of null sets

::: proposition prop:rcfb-null-product (Products of null sets)
Let $A, B \subset \mathbb{R}$ be two null sets of the line. Then every $\mathcal{H}^1$-measurable set $E \subset A \times B$ is purely $1$-unrectifiable.
:::

::: proof
Suppose that $\mathcal{H}^1(E \cap f(\mathbb{R})) > 0$ for some Lipschitz map $f$. The set $E \cap f(\mathbb{R})$ is $1$-rectifiable. By @thm:rcfb-c1 a curve of class $C^1$ meets it in a set of positive length. Near each of its points the curve is a graph over one of the two axes, with a slope of at most $2$. So there is a $C^1$ function $\psi$ on an interval $I$ with $|\psi'| \le 2$ such that $E$ meets the graph $\{ (x, \psi(x)) : x \in I \}$ in a set of positive length, or the same with the two axes exchanged. The points of $E$ on this graph have $x \in A$. So they lie in the image of the null set $A \cap I$ under the Lipschitz map $x \mapsto (x, \psi(x))$, which is a null set. This is a contradiction. The other case uses $B$.
:::

## The four-corner set

::: theorem thm:rcfb-four-corner (The four-corner set)
The set $F$ satisfies $\frac{3}{\sqrt5} \le \mathcal{H}^1(F) \le \sqrt2$ and has dimension $1$. It is purely $1$-unrectifiable. For almost every $\theta \in [0, \pi)$ its projection $p_\theta(F)$ is a null set of the line, where $p_\theta(x) = x \cdot (\cos \theta, \sin \theta)$.
:::

The bounds are those of @ex:rcfb-two-bounds. The set $C$ is a null set, since $2^k$ intervals of the length $4^{-k}$ cover it for every $k$. So $F = C \times C$ is purely unrectifiable by @prop:rcfb-null-product.

Before we prove the last claim, look at a few directions. The projection $p_0(F) = C$ is a null set. For $\theta = \frac\pi4$ we project onto $\frac{1}{\sqrt2}(C + C)$. The digit sums lie in $\{0, 3, 6\}$, so $3^k$ intervals of the length $\sqrt2 \cdot 4^{-k}$ cover this set, and it is a null set too. But for $\theta = \arctan 2$ the projection is $\frac{1}{\sqrt5} [0, 3]$, by @eq:rcfb-onto. @fig:rcfb-projection shows the length of $p_\theta(F_k)$ for the first stages. The curves go down as $k$ grows, but not at every angle.

::: figure fig:rcfb-projection {fig=n20-rcfb-projection width=0.85}
The length of the projection $p_\theta(F_k)$ for $k = 1, 2, 3, 4$ against the angle. The curves are symmetric about $45$ degrees. At $\arctan 2$, about $63.4$ degrees, all of them have the value $3/\sqrt5$.
:::

::: proof
It remains to show that almost all projections are null sets. The idea is taken from [@peressimonsolomyak2003]. In a direction with a projection of positive length, two pieces of $F$ would have nearly the same projection. But the projections of the pieces can overlap only in null sets.

For $\theta \in \mathbb{R}$ let $S_\theta = p_\theta(F)$, a compact set. Let $\Lambda$ be the set of all $\theta$ with $|S_\theta| > 0$. For each $\eta > 0$ the set $\{ \theta : |S_\theta| < \eta \}$ is open, so $\Lambda$ is a Borel set. Let $D_k$ be the set of the lower left corners of the $4^k$ squares of level $k$. The part of $F$ in such a square is $d + 4^{-k} F$ with $d \in D_k$. Its projection is $p_\theta(d) + 4^{-k} S_\theta$, a *piece of level $k$* of $S_\theta$. Any two points of $D_k$ have a distance of at most $\sqrt2$.

*Step 1: pieces of one level overlap in null sets.* The set $S_\theta$ is the union of its $4^k$ pieces of level $k$, and each has the measure $4^{-k} |S_\theta|$. The sum of these measures is $|S_\theta|$. So the intersection of two different pieces is a null set.

*Step 2: for $\theta \in \Lambda$ two of the four pieces of level $1$ meet.* Suppose that they are disjoint, and let $\delta > 0$ be the smallest distance between two of them. Two pieces of level $k$ lie in two different subpieces of one piece of some level $l < k$, so their distance is at least $4^{-l} \delta \ge 4^{1-k} \delta$. Let $t \in S_\theta$, and let $J$ be the piece of level $k$ that contains $t$. The open interval of the length $4^{1-k} \delta$ to the right of $\max J$ contains no point of $S_\theta$. It lies in the interval around $t$ with the radius $(\sqrt2 + 4\delta) 4^{-k}$, and its share of this interval does not depend on $k$. So $t$ is no density point of $S_\theta$. This holds for every $t \in S_\theta$, and by @thm:ldiff-density $|S_\theta| = 0$. This contradicts $\theta \in \Lambda$.

*Step 3: pieces that are nearly equal.* For $\varepsilon \in (0, 1)$ let
$$ V_\varepsilon = \big\{ \theta \in \mathbb{R} : |p_\theta(d - d')| \le \varepsilon 4^{-k} \text{ for some } k \ge 1 \text{ and some } d \ne d' \text{ in } D_k \big\} . $$
This is a countable union of closed sets. We show that $\Lambda \setminus V_\varepsilon$ is a null set.

Let $\theta \in \Lambda$. By Step 2 there are points $x, x' \in F$ in two different squares of level $1$ with $p_\theta(x) = p_\theta(x')$. For $k \ge 1$ let $d, d' \in D_k$ be the corners of the squares of level $k$ that contain $x$ and $x'$, and let $z = d - d'$. Then $|x - d| \le \sqrt2 \cdot 4^{-k}$ and $|x' - d'| \le \sqrt2 \cdot 4^{-k}$, so $|p_\theta(z)| \le 2\sqrt2 \cdot 4^{-k}$. Two different squares of level $1$ have a distance of at least $\frac12$, so $|z| \ge \frac12$.

The function $\alpha \mapsto p_\alpha(z)$ is $|z|$ times a shifted cosine. Let $\theta_1$ be the zero of it that is closest to $\theta$. Then $|\theta - \theta_1| \le \frac\pi2$ and $|z| \, |\sin(\theta - \theta_1)| \le 2\sqrt2 \cdot 4^{-k}$. Since $|\sin s| \ge \frac2\pi |s|$ for $|s| \le \frac\pi2$, this gives $|\theta - \theta_1| \le 2\sqrt2 \, \pi \, 4^{-k} < 9 \cdot 4^{-k}$. For $|\alpha - \theta_1| \le \frac{\varepsilon}{\sqrt2} 4^{-k}$ we have $|p_\alpha(z)| \le |z| \, |\alpha - \theta_1| \le \varepsilon 4^{-k}$, and so $\alpha \in V_\varepsilon$.

So for each $k$ the interval around $\theta$ with the radius $10 \cdot 4^{-k}$ contains an interval of the length $\sqrt2 \, \varepsilon 4^{-k}$ in $V_\varepsilon$. Hence no point $\theta \in \Lambda$ is a density point of $\mathbb{R} \setminus V_\varepsilon$. By @thm:ldiff-density $|\Lambda \setminus V_\varepsilon| = 0$.

*Step 4: the end.* By Step 3 almost every $\theta \in \Lambda$ lies in $V_{1/i}$ for all $i \ge 2$. Suppose that there is such a $\theta$. For each $i$ we get $k$ and $d \ne d'$ in $D_k$ such that $\tau_i = 4^k p_\theta(d - d')$ has $|\tau_i| \le \frac1i$. By Step 1 the pieces of $d$ and $d'$ overlap in a null set. Shift by $-p_\theta(d')$ and multiply by $4^k$. The result is $|S_\theta \cap (S_\theta + \tau_i)| = 0$. On the other hand, for every open set $W \supset S_\theta$ we have $S_\theta + \tau_i \subset W$ for large $i$, and then $|S_\theta \cap (S_\theta + \tau_i)| \ge 2 |S_\theta| - |W|$. Since $|W|$ can be as close to $|S_\theta|$ as we like, this is positive for large $i$. The contradiction shows $|\Lambda| = 0$.
:::

@ex:rcfb-shadow gives a second proof that $F$ is purely unrectifiable. If a rectifiable part of $F$ had positive length, then at most one direction in $[0, \pi)$ would have a null projection, and $F$ has at least the two directions $0$ and $\frac\pi4$.

@fig:rcfb-corner shows why $F$ has no tangent. The four corners of a square of level $k$ belong to $F$. The square has the side $4^{-k}$ and it has at least this width in each direction. So each line has a distance of at least $\frac12 4^{-k}$ from one of the four corners.

This is a statement about points, and we need one about lengths. Let $x \in F$, let $T$ be a line through $0$, and let $Q$ be the square of level $k$ that contains $x$. One corner of $Q$ has a distance of at least $\frac12 4^{-k}$ from the line $x + T$. The square of level $k + 2$ at this corner has the diameter $\sqrt2 \cdot 4^{-k-2} < 0.09 \cdot 4^{-k}$, and the part of $F$ in it has the length $4^{-k-2} \, \mathcal{H}^1(F)$. Put $r = 4^{-k}$. Then the blow-up $\eta_{x,r}(F)$ has at least the length $\frac{1}{16} \mathcal{H}^1(F)$ in the compact set
$$ \big\{ w : |w| \le \sqrt2 , \ |P_{T^\perp} w| \ge 0.4 \big\} . $$
This holds for every $k$, and the set does not meet $T$. If $T$ were the approximate tangent line at $x$, then these lengths would tend to $0$ by @prop:hcov-weak-limits. Hence $F$ has no approximate tangent line at any of its points.

::: figure fig:rcfb-corner {fig=n20-rcfb-corner width=0.6}
A square of level $k$, two later stages of $F$ inside it, and a line. The strip around the line with the half width $\frac12 4^{-k}$ cannot contain all four corners in its interior. The picture is the same for every $k$.
:::

## The projection theorem

The next theorem is stated without proof, and no later proof uses it. "Almost every plane" refers to the measure on $\mathbf{G}(n, m)$ that is invariant under rotations. It is the measure $d\theta$ on the angles for $n = 2$ and $m = 1$.

::: theorem thm:rcfb-besicovitch-federer (Besicovitch-Federer projection theorem)
Let $1 \le m < n$ and let $E \subset \mathbb{R}^n$ be measurable with $\mathcal{H}^m(E) < \infty$. Then $E$ is purely $m$-unrectifiable if and only if $P_T(E)$ is a null set of $T$ for almost every $T \in \mathbf{G}(n, m)$.
:::

One finds a proof of the **Besicovitch-Federer projection theorem** in [@mattila1995, Chapter 18]. For $n = 2$ one half is @ex:rcfb-shadow: a part of $E$ of positive length on a Lipschitz curve has a null projection in at most one direction. The other half is the difficult one, and for the set $F$ we have proved it.

::: check chk:rcfb-unrectifiable
1. In the decomposition of $E = F \cup ([0, 1] \times \{0\})$, which sets are $R$ and $U$?
2. Is a subset of a purely unrectifiable set purely unrectifiable, if it is measurable?
3. The projection of $F$ in the direction $\arctan 2$ has positive length. Why does this not contradict the theorem?
:::
