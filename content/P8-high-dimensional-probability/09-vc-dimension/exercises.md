---
title: Exercises
---

::: exercise exr:vcu-unit-intervals {level=1}
Find the VC dimension of the class of the intervals $[a, a + 1]$ with $a \in \mathbb{R}$.
:::

::: exercise exr:vcu-seven {level=1}
Show that a class with $7$ sets has a VC dimension of at most $2$. Find a class with $7$ sets and the dimension $1$.
:::

::: exercise exr:vcu-three-points {level=1}
Which subsets of $\{1, 2, 3\}$ do the bounded intervals of $\mathbb{R}$, with the empty one, cut out? How many subsets of $\{1, 2, 3\}$ does the class of these subsets shatter? Compare with @lem:vcu-pajor.
:::

::: exercise exr:vcu-one-function {level=1}
1. Let $f$ be integrable. Compute $R_N(\{f\})$.
2. Compute $R_2(\{0, f\})$ for the constant function $f = 1$.
:::

::: exercise exr:vcu-pajor {level=2}
Prove @lem:vcu-pajor by induction on the size of $F$.
:::

::: exercise exr:vcu-powers {level=2}
1. Let $1 \le d \le N$. Show that $\binom Nd \ge (N/d)^d$. So the sum in @eq:vcu-sauer lies between $(N/d)^d$ and $(eN/d)^d$.
2. Let $N \ge 1$ and $d \ge 0$. Show that $\sum_{k \le d} \binom Nk \le (N + 1)^d$. Hint: write a subset with at most $d$ points as a list of $d$ entries.
:::

::: exercise exr:vcu-discs {level=2}
Show that the class of the open discs of the plane has the VC dimension $3$. Hint for the upper bound: at four points find weights $v_i$ with $\sum_i v_i = 0$ and $\sum_i v_i x_i = 0$.
:::

::: exercise exr:vcu-complement {level=2}
Let $\mathcal{A}^c$ be the class of the complements of the sets in $\mathcal{A}$.

1. Show that $\mathcal{A}$ and $\mathcal{A}^c$ shatter the same sets and have the same growth function.
2. Find the VC dimension of $\mathcal{A} \cup \mathcal{A}^c$ for the half-lines $(-\infty, t]$.
:::

::: exercise exr:vcu-tail {level=2}
Prove @prop:vcu-tail.
:::

::: exercise exr:vcu-k-intervals {level=2}
Let $k \ge 1$. Find the VC dimension of the class of all unions of at most $k$ bounded intervals of $\mathbb{R}$.
:::

::: exercise exr:vcu-linear {level=3}
Prove @prop:vcu-linear. For the lower bound find $k$ points at which the values of $f \in L$ can be chosen freely.
:::

::: exercise exr:vcu-radon {level=3}
1. Prove the lemma of Radon: any $n + 2$ different points of $\mathbb{R}^n$ can be divided into two parts whose convex hulls have a common point.
2. Use it, without @prop:vcu-linear, to show that the half-spaces $\{x : \langle a, x \rangle \le b\}$ shatter no set of $n + 2$ points.
3. Show that they shatter the set of $0$ and the $n$ unit vectors $e_1, \ldots, e_n$.
:::

::: exercise exr:vcu-sine {level=3}
1. Prove the claim of @ex:vcu-sine.
2. Which $m$ does the formula give for $N = 3$ and $B = \emptyset$? Check the three signs.
:::

::: exercise exr:vcu-lower {level=3}
Let $\mathcal{A}$ have the finite VC dimension $d \ge 2$, and let $N \ge d$. Let $P$ be the uniform law on a shattered set $F$ of $d$ points, and let $N_j$ be the number of the sample points at the point $j$ of $F$.

1. Show that $\sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \ge \frac12 \sum_{j=1}^d \lvert \frac{N_j}{N} - \frac1d \rvert$.
2. Let $Y = N_1 - \frac Nd$. Show that $\mathbb{E} \lvert Y \rvert \ge (\mathbb{E} Y^2)^{3/2} / (\mathbb{E} Y^4)^{1/2}$ and $\mathbb{E} Y^4 \le 5 (\mathbb{E} Y^2)^2$.
3. Conclude that the mean of the largest error is at least $\frac{1}{2\sqrt{10}} \sqrt{d/N}$.
4. Find a class of the dimension $1$ whose largest error is $0$ for every law and every sample.
:::

::: exercise exr:vcu-net {level=3}
Prove @prop:vcu-net. Let $X$ be the sample and $X'$ a second sample of $N$ points. Let $\mathcal{C}$ be the countable subclass of the rule for suprema.

1. Let $E_1$ be the event that $X$ misses some $C \in \mathcal{C}$ with $P(C) > \frac\varepsilon2$. Show that it is enough to prove $\mathbb{P}(E_1) \le \frac12$.
2. Let $E_2$ be the event that $X$ misses some $C \in \mathcal{C}$ of which $X'$ has at least $\varepsilon N/4$ points. Show that $\mathbb{P}(E_2) \ge \frac12 \mathbb{P}(E_1)$.
3. Exchange $X_i$ and $X_i'$ with the probability $\frac12$ for each $i$, and show that $\mathbb{P}(E_2) \le \Pi(2N) \, 2^{-\varepsilon N/4}$.
4. Put in the size of $N$.
:::

::: exercise exr:vcu-haussler {level=4 source=haussler1995}
Let $\mathcal{A}$ have the finite VC dimension $d \ge 1$, let $P$ be a law and $0 < \varepsilon \le 1$. Prove that $P(\mathcal{A}, d_P, \varepsilon) \le 2 (4e/\varepsilon^2)^d$.

1. Let $V \subset \{0, 1\}^m$ be a nonempty set. As a class of subsets of $\{1, \ldots, m\}$ let it have a VC dimension of at most $d$. Join two vectors of $V$ by an edge if they differ at exactly one place. Show that there are at most $d \lvert V \rvert$ edges.
2. Let each $v \in V$ have a weight $w(v) \ge 0$, and let an edge have the smaller one of the weights of its two ends. Show that the weights of all edges have a sum of at most $d \sum_v w(v)$.
3. Let $A_1, \ldots, A_k \in \mathcal{A}$ have distances of at least $\varepsilon$. Take $s = \lceil 4d/\varepsilon^2 \rceil$ independent points with the law $P$. Let $V$ be the set of the vectors $(\mathbf{1}_{A_i}(Y_1), \ldots, \mathbf{1}_{A_i}(Y_s))$, and let $w(v)$ be the number of the indices $i$ with the vector $v$. Find a lower bound for the mean weight of the edges at the last place, for fixed $Y_1, \ldots, Y_{s-1}$.
4. Conclude. Why is there no $\log k$ in this proof?
:::

::: exercise exr:vcu-table {level=2 compute=true}
Let $P$ be the standard Gaussian law on $\mathbb{R}^2$. The function `HalfPlaneError` in `examples/P8/vc/` gives the largest error over all half-planes for a sample.

1. Estimate the mean of the largest error for $N = 10, 30, 100, 300$ and $1{,}000$, and compare it with the bound of @thm:vcu-uniform with $c(N)$ in place of $\Pi(N)$.
2. Multiply the means by $\sqrt N$. Do you see a factor $\sqrt{\log N}$?
:::

::: exercise exr:vcu-lean-line {level=2 lean=true}
Prove @prop:vcu-half-spaces for $n = 1$ in Lean: the sets $\{x : ax \le b\}$ shatter $\{0, 1\}$ and no set of three points.

```lean
example :
    (∀ B ⊆ ({0, 1} : Finset ℝ), ∃ a b : ℝ, ∀ x ∈ ({0, 1} : Finset ℝ), x ∈ B ↔ a * x ≤ b) ∧
    ∀ F : Finset ℝ, F.card = 3 → ∃ B ⊆ F, ¬ ∃ a b : ℝ, ∀ x ∈ F, x ∈ B ↔ a * x ≤ b := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with the class of all finite sets why a rule with no error on the sample can be useless for new points. What does the VC dimension have to do with it?
- **Discuss.** A company tries $1{,}000$ rules on the same test data and reports the error of the best one. How far can this number be from the truth, and which result of this chapter would you use to correct it?
- **Project.** Write a program that finds the VC dimension of the triangles, or of the squares with sides parallel to the axes, by a search over random points. Which part of the answer can a search never prove?
