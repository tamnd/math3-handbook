---
title: Gaussian width and random subspaces
---

The mean $\mathbb{E} \sup_{t \in T} \langle g, t \rangle$ is a size of a set $T$, like the diameter or the volume. It has its own name and rules.

::: definition def:gcp-width (Gaussian width) {lean="none: not in Mathlib"}
Let $T \subseteq \mathbb{R}^n$ be nonempty, and let $g$ be a standard Gaussian vector in $\mathbb{R}^n$. The number
$$ w(T) = \mathbb{E} \sup_{t \in T} \langle g, t \rangle \in [0, \infty] $$ {#eq:gcp-width}
is the **Gaussian width** of $T$.
:::

For a unit vector $u$ the number $\sup_{s, t \in T} \langle u, s - t \rangle$ is the distance of the two supporting planes of $T$ with the normal direction $u$, as in @fig:gcp-width. By rule 3 below, $w(T)$ is half the mean of this distance for $u = g/\lvert g \rvert$, with the weight $\lvert g \rvert$.

::: figure fig:gcp-width {fig=p8-gcp-width width=0.7}
A convex set and its width in the direction $u$. The dashed lines are orthogonal to $u$. They touch the set at a point $t$ with the largest $\langle u, t \rangle$ and at a point $s$ with the smallest $\langle u, s \rangle$.
:::

::: proposition prop:gcp-width (Rules for the width) {lean="none: not in Mathlib"}
Let $S, T \subseteq \mathbb{R}^n$ be nonempty, and let $\Delta(T)$ be the diameter of $T$.

1. If $S \subseteq T$, then $w(S) \le w(T)$. The closure and the convex hull of $T$ have the width $w(T)$.
2. $w(UT + y) = w(T)$ for each orthogonal matrix $U$ and each $y \in \mathbb{R}^n$. Also $w(S + T) = w(S) + w(T)$, and $w(aT) = \lvert a \rvert w(T)$ for $a \in \mathbb{R}$.
3. $w(T) = \frac12 \mathbb{E} \sup_{s, t \in T} \langle g, s - t \rangle$.
4. $\frac1{\sqrt{2\pi}} \Delta(T) \le w(T) \le \frac{\sqrt n}2 \Delta(T)$. So $w(T)$ is finite exactly when $T$ is bounded.
5. If $\psi : T \to \mathbb{R}^k$ satisfies $\lvert \psi(s) - \psi(t) \rvert \le \lvert s - t \rvert$ for all $s, t \in T$, then $w(\psi(T)) \le w(T)$.
:::

The proof is @exr:gcp-width-rules. Rule 5 is the inequality of Sudakov and Fernique.

::: proposition prop:gcp-width-table (Widths of some sets) {lean="none: not in Mathlib"}
1. The unit sphere and the unit ball of $\mathbb{R}^n$ have the width $a_n = \mathbb{E} \lvert g \rvert$, and $\sqrt{n - 1} \le a_n \le \sqrt n$.
2. The cube $[-1, 1]^n$ has the width $n \sqrt{2/\pi}$.
3. The ball $\{ x : \sum_i \lvert x_i \rvert \le 1 \}$ of $\ell^1$ has the width $\mathbb{E} \max_i \lvert g_i \rvert \le \sqrt{2 \log(2n)}$. The set of its $2n$ vertices has the same width.
4. The set of the unit vectors with at most $s$ coordinates that are not zero, $1 \le s \le n$, has a width of at most $\sqrt s + \sqrt{2 s \log(en/s)}$.
5. A set of $N$ points in a ball of radius $r$ has a width of at most $r \sqrt{2 \log N}$.
:::

::: proof
1. The supremum is $\lvert g \rvert$. For the lower bound see @exr:gcp-mean-length.
2. The supremum is $\sum_i \lvert g_i \rvert$, and $\mathbb{E} \lvert g_i \rvert = \sqrt{2/\pi}$.
3. For $\sum_i \lvert x_i \rvert \le 1$ we have $\langle g, x \rangle \le \max_i \lvert g_i \rvert$, with equality at a vertex $\pm e_i$. The bound is @prop:sgv-maximum with $\sigma = 1$.
4. This is @exr:gcp-sparse.
5. By rule 2 we may take the centre of the ball as $0$. Then $\langle g, t \rangle \sim N(0, \lvert t \rvert^2)$ with $\lvert t \rvert \le r$, and @prop:sgv-maximum applies.
:::

The cube and the ball $\sqrt n B$ around it have widths of the same order $n$. The ball of $\ell^1$ and the largest ball $\frac1{\sqrt n} B$ in it have the widths of the order $\sqrt{\log n}$ and $1$. So for the width the ball of $\ell^1$ is small, although its diameter is $2$.

## Random subspaces that miss a set {#sec:gcp-escape}

Let $E$ be a random subspace of $\mathbb{R}^n$ and $T$ a set on the sphere $S^{n-1}$. When does $E$ miss $T$? The kernel of a Gaussian $m \times n$ matrix $G$ with $m \le n$ gives such a subspace. Its dimension is $n - m$ almost surely. For an orthogonal matrix $Q$ the matrix $GQ$ has the law of $G$, and its kernel is $Q^{\mathsf T} \ker G$. So the law of $\ker G$ is invariant under rotations, as in Section 3.7. There is only one invariant law on the subspaces of a given dimension, by the uniqueness of the Haar measure of the orthogonal group (@thm:rmk-haar).

::: theorem thm:gcp-escape (Gordon's escape theorem) {lean="none: not in Mathlib"}
Let $T \subseteq S^{n-1}$ be closed and nonempty, let $G$ be an $m \times n$ matrix with independent $N(0, 1)$ entries, and let $a_m = \mathbb{E} \lvert g^{(m)} \rvert$. Then
$$ \mathbb{E} \min_{x \in T} \lvert Gx \rvert \ge a_m - w(T) . $$ {#eq:gcp-escape-mean}
If $w(T) < a_m$, then
$$ \mathbb{P}( \ker G \cap T \ne \emptyset ) \le \exp\Big( - \frac{(a_m - w(T))^2}2 \Big) . $$ {#eq:gcp-escape}
:::

This is **Gordon's escape theorem**. The condition is on the codimension $m$, since $a_m$ is about $\sqrt m$. @fig:gcp-escape shows the smallest case.

::: figure fig:gcp-escape {fig=p8-gcp-escape width=0.55}
A closed set $T$ on the unit sphere of $\mathbb{R}^3$, and a line through $0$ that misses it. Here $m = 2$.
:::

::: proof
The inequality @eq:gcp-gordon-finite holds for each finite set $E \subseteq T$ and each finite $F \subseteq S^{m-1}$. Let $E$ and $F$ grow to countable dense subsets of $T$ and $S^{m-1}$. As in the proof of @thm:gcp-gaussian-matrix we get
$$ \mathbb{E} \min_{x \in T} \langle g, x \rangle + a_m \le \mathbb{E} \min_{x \in T} \lvert Gx \rvert . $$
The first term is $-w(T)$, since $-g$ has the law of $g$.

The function $\Psi(G) = \min_{x \in T} \lvert Gx \rvert$ satisfies $\lvert \Psi(G) - \Psi(G') \rvert \le \lVert G - G' \rVert \le \lVert G - G' \rVert_F$. The set $T$ is compact, so $\ker G$ meets $T$ exactly when $\Psi(G) = 0$. This event is contained in $\{ \Psi - \mathbb{E} \Psi \le -(a_m - w(T)) \}$, and @thm:lsi-herbst gives @eq:gcp-escape.
:::

If $T$ is not closed, use the theorem for its closure, which has the same width. The condition is sharp for a sphere $T = S^{n-1} \cap L$ in a subspace $L$ of dimension $k$. Then $w(T) = a_k$, and $a_k < a_m$ says $k < m$. For $k > m$ every subspace of dimension $n - m$ meets $T$.

::: example ex:gcp-cap (A plane that misses a cap in $\mathbb{R}^{100}$)
Let $T$ be the cap of all $x \in S^{99}$ with the angle at most $45^\circ$ to $e_1$. A point of $T$ is $x = x_1 e_1 + x'$ with $x_1 \in [\frac{1}{\sqrt2}, 1]$ and $\lvert x' \rvert \le \frac1{\sqrt2}$. So with $g = g_1 e_1 + g'$
$$ w(T) \le \mathbb{E} \max\big( g_1, \tfrac{1}{\sqrt2} g_1 \big) + \tfrac1{\sqrt2} \, \mathbb{E} \lvert g' \rvert = \Big( 1 - \frac1{\sqrt2} \Big) \frac1{\sqrt{2\pi}} + \frac{a_{99}}{\sqrt2} = 7.13 . $$
A random plane is the kernel of a $98 \times 100$ matrix, and $a_{98} = 9.87$. So it meets the cap with a probability of at most $e^{-2.74^2/2} \le 0.024$. The true probability is $2^{-49}$, because the squared length of the projection of $e_1$ to the plane is larger than $\frac12$ with this probability. The theorem uses only the width, and it holds for sets where no direct computation is possible.
:::

::: check chk:gcp-width
1. Why is $w(T)$ not changed by a translation, although $\mathbb{E} \sup_T \lvert \langle g, t \rangle \rvert$ is?
2. A closed set $T \subseteq S^{n-1}$ has $w(T) \le 5$. For which $m$ does @eq:gcp-escape show that $\ker G$ misses $T$ with a probability of at least $0.99$?
:::
