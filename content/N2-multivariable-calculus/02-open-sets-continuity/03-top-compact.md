---
title: Compact sets
---

On the line, a closed interval $[a, b]$ has a property that open intervals and the whole line lack: each sequence in it has a subsequence that converges to a point of the interval. N1 used this property to prove the extreme value theorem. This section finds all the sets of $\mathbb{R}^n$ with the same property.

A set $A \subseteq \mathbb{R}^n$ is [bounded]{.idx} if it lies in some ball $B(\mathbf{0}, R)$. A sequence is bounded if the set of its terms is bounded. By @eq:rn-coordinate-bound and @eq:rn-norm-inequalities, a set is bounded exactly when each coordinate is bounded on it, that is, when it lies in a box $[-R, R]^n$.

::: theorem thm:bolzano-weierstrass-rn (Bolzano-Weierstrass theorem in $\mathbb{R}^n$)
Each bounded sequence in $\mathbb{R}^n$ has a convergent subsequence.
:::

::: proof
The terms lie in a cube $Q_0 = [-R, R]^n$ of side $L = 2R$. Halve each side of $Q_0$. This cuts $Q_0$ into $2^n$ closed cubes of side $L/2$, as in @fig:top-boxes-bw. Infinitely many indices $k$ have $\mathbf{x}_k$ in $Q_0$, so infinitely many have $\mathbf{x}_k$ in one of the $2^n$ smaller cubes. Call that cube $Q_1$. Halve $Q_1$ in the same way and choose a cube $Q_2$ of side $L/4$ that contains $\mathbf{x}_k$ for infinitely many $k$. Going on, we get cubes $Q_0 \supseteq Q_1 \supseteq Q_2 \supseteq \cdots$, with $Q_j$ of side $L/2^j$ and with infinitely many terms in each one.

Choose $k_1$ with $\mathbf{x}_{k_1} \in Q_1$, then $k_2 > k_1$ with $\mathbf{x}_{k_2} \in Q_2$, and so on. This is possible because each $Q_j$ contains terms with arbitrarily large indices. For each coordinate $i$, the sides of the cubes in direction $i$ form nested closed intervals whose lengths tend to 0. By @prop:reals-nested-intervals they have exactly one common point $a_i$. The point $\mathbf{a} = (a_1, \dots, a_n)$ lies in each cube $Q_j$. Two points of a cube of side $s$ have distance at most $\sqrt{n} \, s$, the length of its diagonal. So
$$ \lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert \le \sqrt{n} \, \frac{L}{2^j} \to 0 , $$
and the subsequence $(\mathbf{x}_{k_j})$ converges to $\mathbf{a}$.
:::

::: lean thm:bolzano-weierstrass-rn
:::

::: figure fig:top-boxes-bw {fig=n2-boxes-bw width=0.65}
The proof of @thm:bolzano-weierstrass-rn in the plane. The square $Q_0$ is cut into four squares, and $Q_1$ is one that contains infinitely many terms of the sequence. Then $Q_1$ is cut into four, and so on. The nested squares $Q_0 \supseteq Q_1 \supseteq Q_2 \supseteq Q_3$ shrink to one point $\mathbf{a}$, the limit of a subsequence.
:::

There is a second proof, with the theorem of N1 only. The first coordinates $x_{k,1}$ form a bounded sequence of numbers, so a subsequence of $(\mathbf{x}_k)$ has convergent first coordinates (@thm:bolzano-weierstrass). Take a subsequence of that subsequence whose second coordinates converge, and so on for $n$ steps. A subsequence of a convergent sequence has the same limit, so after $n$ steps all coordinates converge. The proof by cubes is the one that generalizes to the cubes of the integral in Chapter 10.

::: definition def:compact-rn (Compact set)
A set $K \subseteq \mathbb{R}^n$ is **compact** if each sequence of points of $K$ has a subsequence that converges to a point of $K$.
:::

::: lean def:compact-rn
:::

::: theorem thm:heine-borel (Heine-Borel theorem)
A set $K \subseteq \mathbb{R}^n$ is compact if and only if it is closed and bounded.
:::

::: proof
Let $K$ be closed and bounded, and let $(\mathbf{x}_k)$ be a sequence in $K$. It is bounded, so by @thm:bolzano-weierstrass-rn it has a subsequence that converges to some $\mathbf{a}$. The terms lie in the closed set $K$, so $\mathbf{a} \in K$ by @prop:top-closed-sequences. Thus $K$ is compact.

Conversely, let $K$ be compact. If $K$ were not bounded, there would be points $\mathbf{x}_k \in K$ with $\lVert \mathbf{x}_k \rVert > k$. Each subsequence is then unbounded, but a convergent sequence is bounded (the proof of @prop:convergent-bounded works with the norm). So no subsequence converges, a contradiction. If $K$ were not closed, there would be a sequence in $K$ that converges to a point $\mathbf{a} \notin K$, by @prop:top-closed-sequences. Each of its subsequences converges to $\mathbf{a}$ too, so none converges to a point of $K$, a contradiction again.
:::

::: lean thm:heine-borel
:::

::: example ex:top-compact-sets (Compact sets and sets that are not compact)
1. Closed balls $\overline{B}(\mathbf{a}, r)$, closed boxes $[a_1, b_1] \times \dots \times [a_n, b_n]$, spheres $\{\lVert \mathbf{x} \rVert = r\}$ and finite sets are closed and bounded, so they are compact.
2. The open ball $B(\mathbf{0}, 1)$ is bounded but not closed. The sequence $(1 - 1/k) \mathbf{e}_1$ in it converges to $\mathbf{e}_1$, outside the ball, so no subsequence has its limit in the ball.
3. The hyperbola $\{(x, y) : xy = 1\}$ is closed but not bounded. The sequence $(k, 1/k)$ in it has no convergent subsequence.
:::

::: remark rem:top-open-covers (Compactness by open covers)
Many books define compactness in another way. A family of open sets whose union contains $K$ is an [open cover]{.idx} of $K$. The set $K$ is compact in that sense if each open cover of $K$ has a finite subfamily that covers $K$. In $\mathbb{R}^n$ the two definitions agree, and both mean closed and bounded. @exr:top-lebesgue-number proves one half of this. In the spaces of later volumes, such as spaces of functions, the definition by covers is the one that works in general, and closed and bounded sets need not be compact.
:::

::: check chk:top-compact
Which of these sets are compact: the square $[0, 1]^2$; the line $y = 2x$; the set $\{(x, y) : x^2 + 4y^2 \le 4\}$; the set $\{1/k : k \ge 1\}$ in $\mathbb{R}$?
:::
