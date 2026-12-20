---
title: Compact sets of R^m and of sequence spaces
---

The main theorem of @sec:cpt-equivalence turns the question of compactness into two questions: is the set complete, and is it totally bounded? In $\mathbb{R}^m$ both have easy answers. In $\ell^2$ the second one is the hard part, and the answer depends on the tails of the sequences.

## The theorem of Heine and Borel

::: theorem thm:cpt-heine-borel (Heine-Borel theorem)
A subset of $\mathbb{R}^m$, with any of the metrics $d_1$, $d_2$ and $d_\infty$, is compact exactly when it is closed and bounded.
:::

::: proof
A compact set is closed and bounded by @prop:cpt-closed-bounded. Conversely, let $K$ be closed and bounded. The space $\mathbb{R}^m$ is complete (@prop:cmpl-rm-complete), so $K$ is complete by @thm:cmpl-closed-subspace. It is totally bounded by @prop:cpt-rm-totally-bounded. By @thm:cpt-sequential-equivalence it is compact.
:::

::: lean thm:cpt-heine-borel
:::

This proof goes through sequences, since the main theorem does. The original proofs worked with covers only, by halving. Here is such a proof. It does not use sequences, except inside Cantor's intersection theorem.

::: proof (A second proof, by bisection)
By @prop:cpt-closed-subset it suffices to show that a cube $Q_0 = [-R, R]^m$ is compact, since each closed bounded set lies in such a cube. The three metrics have the same open sets, so they have the same open covers, and we may use $d_\infty$. For it, the diameter of a cube is its side. Let $\mathcal{U}$ be an open cover of $Q_0$, and suppose that no finite subfamily covers $Q_0$.

Halve each side of $Q_0$. This cuts $Q_0$ into $2^m$ closed cubes of side $R$. If each of them had a finite subcover, together they would give one for $Q_0$. So some cube $Q_1$ among them has no finite subcover. Repeating this, we find closed cubes $Q_0 \supseteq Q_1 \supseteq Q_2 \supseteq \cdots$, where $Q_k$ has side $2R/2^k$ and no finite subcover (@fig:cpt-bisection).

By @thm:cmpl-cantor-intersection, the cubes have a common point $x$. Some member $U$ of $\mathcal{U}$ contains $x$, and some ball $B(x, r)$ lies in $U$. Choose $k$ with $2R/2^k < r$. Each point $y \in Q_k$ has $d_\infty(y, x) \le 2R/2^k < r$, since both points lie in $Q_k$. So $Q_k \subseteq U$, and the one set $U$ is a finite subcover of $Q_k$. This contradicts the choice of $Q_k$.
:::

::: figure fig:cpt-bisection {fig=n3-cpt-bisection width=0.75}
The bisection in the second proof, for $m = 2$. The square $Q_0$ is cut into four squares, and $Q_1$ is one that has no finite subcover. It is cut again, and so on. The shaded squares close in on one point $x$, and an open set of the cover that contains $x$ swallows a whole square $Q_k$.
:::

The theorem makes many sets compact at once. In $\mathbb{R}^m$, closed balls, spheres, closed cubes and finite unions of them are compact. So is the set $\{ (x, y) : x^2 + y^4 \le 1 \}$: it is closed since the condition is a non-strict inequality between continuous functions, and bounded since it lies in the square $[-1, 1]^2$. The set $\{ (x, y) : xy = 1 \}$ is closed and not bounded, so it is not compact.

## Closed bounded sets that are not compact

In the spaces of sequences and functions, closed and bounded no longer suffice.

::: proposition prop:cpt-l2-ball (The closed unit ball of $\ell^2$ is not compact)
The closed unit ball $\{ x \in \ell^2 : d_2(x, 0) \le 1 \}$ is closed and bounded, but it is not compact.
:::

::: proof
It is a closed ball, so it is closed, and it is bounded. It is not totally bounded by @ex:cpt-l2-ball-not-tb, so it is not compact by @thm:cpt-sequential-equivalence. Directly, the sequence $(e^{(n)})$ of unit vectors in it has no convergent subsequence.
:::

The same holds for the closed unit balls of $\ell^1$ and $\ell^\infty$, by the unit vectors, and for the closed unit ball of $C[0, 1]$ with the uniform distance, by the tent functions of @sec:cpt-sequential. The closed unit ball of $\ell^1$ is the subject of @exr:cpt-l1-ball. Chapter 7 proves that this is no accident. In a normed space, the closed unit ball is compact exactly when the space has finite dimension.

## The Hilbert cube

Compact sets in $\ell^2$ exist, but they must be thin far out. The standard example lets the $n$-th term vary in an interval whose length shrinks with $n$.

::: definition def:cpt-hilbert-cube (Hilbert cube)
The **Hilbert cube** is the set
$$ H = \{ x \in \ell^2 : 0 \le x_n \le 1/n \text{ for each } n \ge 1 \} $$
with the metric $d_2$ of $\ell^2$.
:::

::: lean def:cpt-hilbert-cube
:::

Each sequence with $0 \le x_n \le 1/n$ lies in $\ell^2$, since $\sum 1/n^2$ converges. So $H$ is the product of the intervals $[0, 1/n]$, placed inside $\ell^2$ (@fig:cpt-hilbert-cube).

::: figure fig:cpt-hilbert-cube {fig=n3-cpt-hilbert-cube width=1}
A point $x$ of the Hilbert cube. The grey bars are the intervals $[0, 1/n]$ for $n = 1, \dots, 14$, and the coloured dots show the terms $x_n$, one in each bar. The bars shrink, so the terms far out are small for each point of the cube at once.
:::

::: proposition prop:cpt-hilbert-cube (The Hilbert cube is compact)
The Hilbert cube $H$ is a compact set of $\ell^2$.
:::

::: proof
The set $H$ is closed in $\ell^2$. If $x^{(k)} \in H$ and $x^{(k)} \to x$ in $\ell^2$, then $|x^{(k)}_n - x_n| \le d_2(x^{(k)}, x)$, so each term converges. Limits keep the inequalities $0 \le x^{(k)}_n \le 1/n$, so $x \in H$. The space $\ell^2$ is complete (@prop:cmpl-l2-complete), so by @cor:cpt-closed-totally-bounded it suffices to show that $H$ is totally bounded.

Let $\varepsilon > 0$. Choose $N$ with $\sum_{n > N} 1/n^2 < \varepsilon^2 / 4$, which is possible since the series converges. For $x \in H$ let $P(x) = (x_1, \dots, x_N, 0, 0, \dots)$. Then
$$ d_2(x, P(x))^2 = \sum_{n > N} x_n^2 \le \sum_{n > N} \frac{1}{n^2} < \frac{\varepsilon^2}{4} . $$
The sequences that vanish after place $N$ form a copy of $\mathbb{R}^N$ with the metric $d_2$. In it, the set $P(H)$ is bounded, so it has a finite $(\varepsilon/2)$-net $G$ by @prop:cpt-rm-totally-bounded. For $x \in H$ choose $g \in G$ with $d_2(P(x), g) < \varepsilon/2$. Then $d_2(x, g) \le d_2(x, P(x)) + d_2(P(x), g) < \varepsilon$. So $G$ is a finite $\varepsilon$-net of $H$.
:::

The proof used only that the tails $\sum_{n > N} x_n^2$ are small for all $x \in H$ at once. @exr:cpt-l2-tails shows that this condition, together with closed and bounded, characterizes the compact sets of $\ell^2$. The cube of all sequences with $0 \le x_n \le 1$ does not lie in $\ell^2$. The set of the $x \in \ell^2$ with $0 \le x_n \le 1$ lies in it, contains the unit vectors, and is not compact.

::: check chk:cpt-heine-borel
1. Which of these sets are compact: the closed unit ball of $\mathbb{R}^5$ with $d_1$, the set $\{ x \in \mathbb{R}^2 : 1 \le d_2(x, 0) < 2 \}$, the graph $\{ (x, \sin(1/x)) : 0 < x \le 1 \}$?
2. Show that the set $\{ x \in \ell^2 : |x_n| \le 2^{-n} \text{ for each } n \}$ is compact.
3. In the second proof of @thm:cpt-heine-borel, where is it used that the cubes $Q_k$ are closed?
:::

## Compact sets in R^n again {#sec:cpt-link-n2 link=N2}

N2, Chapter 2 defined a compact set of $\mathbb{R}^n$ by sequences (@def:compact-rn), that is, as a sequentially compact set. It proved that these are the closed bounded sets (@thm:heine-borel), with the theorem of Bolzano and Weierstrass in $\mathbb{R}^n$ (@thm:bolzano-weierstrass-rn). A remark there (@rem:top-open-covers) described compactness by open covers, and @exr:top-lebesgue-number proved the Lebesgue number lemma in $\mathbb{R}^n$ and derived finite subcovers from it.

This chapter places those results in each metric space. The sequential definition of N2 and the definition by covers used here agree in each metric space, by @thm:cpt-sequential-equivalence. The proof that a sequentially compact set is compact is the argument of @exr:top-lebesgue-number, with a finite $\delta$-net in place of the cubes of $\mathbb{R}^n$. What does not carry over is the step from bounded to compact. In $\mathbb{R}^n$ a bounded set is totally bounded, and in $\ell^2$, $\ell^\infty$ and $C[0, 1]$ it need not be. So in these spaces closed and bounded is replaced by closed and totally bounded, or, for sets of sequences, by closed, bounded and with uniformly small tails.
