---
title: Complete spaces
---

::: definition def:cmpl-complete (Complete metric space)
A metric space $X$ is a **complete metric space**, or is **complete**, when each Cauchy sequence in $X$ converges to a point of $X$.
:::

::: lean def:cmpl-complete
:::

The words "of $X$" matter. The sequence of decimal approximations of $\sqrt 2$ converges in $\mathbb{R}$, but it has no limit in $\mathbb{Q}$, so $\mathbb{Q}$ is not complete. By @prop:cmpl-cauchy-bounded, a space is complete exactly when its Cauchy sequences are the same as its convergent sequences.

The real line is complete. This is the Cauchy criterion of N1 (@thm:cauchy-criterion), and N1 derives it from the completeness axiom (@def:reals-complete-field) by the theorem of Bolzano and Weierstrass. The converse also holds: an ordered field with the Archimedean property in which each Cauchy sequence converges satisfies the completeness axiom (@exr:cmpl-nested-intervals). So for the real numbers, completeness in the sense of metric spaces is the completeness of N1. A discrete space is complete, by part 2 of @ex:cmpl-cauchy-examples.

::: proposition prop:cmpl-rm-complete (The space $\mathbb{R}^m$ is complete)
The space $\mathbb{R}^m$ is complete for each of the metrics $d_1$, $d_2$ and $d_\infty$.
:::

::: proof
The three metrics have the same Cauchy sequences and the same convergent sequences, so it suffices to treat $d_\infty$. Let $(x_n)$ be a Cauchy sequence for $d_\infty$, with coordinates $x_n = (x_{n,1}, \dots, x_{n,m})$. For each $k$ we have $|x_{n,k} - x_{l,k}| \le d_\infty(x_n, x_l)$, so the $k$-th coordinates form a Cauchy sequence of real numbers. By the Cauchy criterion it has a limit $y_k$. Let $y = (y_1, \dots, y_m)$. Given $\varepsilon > 0$, there is for each $k$ an $N_k$ with $|x_{n,k} - y_k| < \varepsilon$ for $n \ge N_k$. For $n \ge \max(N_1, \dots, N_m)$ we get $d_\infty(x_n, y) < \varepsilon$. So $x_n \to y$.
:::

::: lean prop:cmpl-rm-complete
:::

The maximum over finitely many coordinates is the step that fails for sequences, and @sec:cmpl-function-spaces treats the spaces of sequences and functions with a different argument.

## Closed subspaces

Many complete spaces are subsets of a larger complete space. The next theorem says which subsets inherit the property.

::: theorem thm:cmpl-closed-subspace (Complete subspaces)
Let $Y$ be a subset of a metric space $X$, with the subspace metric.

1. If $Y$ is complete, then $Y$ is a closed set of $X$.
2. If $X$ is complete and $Y$ is a closed set of $X$, then $Y$ is complete.

So a subset of a complete space is complete exactly when it is closed.
:::

::: proof
For part 1, let $y_n \in Y$ and $y_n \to x$ in $X$. By @prop:cmpl-cauchy-bounded the sequence $(y_n)$ is a Cauchy sequence. The distances in $Y$ are the distances in $X$, so it is a Cauchy sequence of $Y$, and it has a limit $y \in Y$. It then converges to $y$ in $X$ as well, and limits in $X$ are unique, so $x = y \in Y$. By @thm:mtop-closed-sequential, $Y$ is closed.

For part 2, let $(y_n)$ be a Cauchy sequence of $Y$. It is a Cauchy sequence of $X$, so it has a limit $x$ in $X$. Since $Y$ is closed, @thm:mtop-closed-sequential gives $x \in Y$. So $(y_n)$ converges in $Y$.
:::

::: lean thm:cmpl-closed-subspace
:::

Part 1 holds in each metric space $X$, complete or not. It says that a complete space is closed in each space that contains it with the same distances. Part 2 gives many complete spaces at once.

::: example ex:cmpl-complete-examples (Complete and incomplete subspaces)
1. The sets $[a, b]$, $[0, \infty)$, $\mathbb{Z}$ and $\{0\} \cup \{ 1/n : n \ge 1 \}$ are closed sets of $\mathbb{R}$, so they are complete.
2. The sets $(0, 1]$ and $\{ 1/n : n \ge 1 \}$ are not closed in $\mathbb{R}$, so they are not complete. The sequence $1/n$ is a Cauchy sequence in each of them without a limit there.
3. The set $\mathbb{Q}$ is not closed in $\mathbb{R}$, and the set $\mathbb{R} \setminus \mathbb{Q}$ of the irrational numbers is not closed either. Neither of them is complete with the usual distance.
4. The closed unit ball $\{ x : x_1^2 + \dots + x_m^2 \le 1 \}$ and the sphere $\{ x : x_1^2 + \dots + x_m^2 = 1 \}$ are closed sets of $\mathbb{R}^m$, so they are complete.
:::

## Completeness is not a property of the open sets

Two metrics with the same open sets need not agree on completeness. On $\mathbb{R}$, the metric $d(x, y) = |\arctan x - \arctan y|$ is equivalent to the usual metric. The usual metric makes $\mathbb{R}$ complete, while for $d$ the sequence $x_n = n$ is a Cauchy sequence without a limit (part 4 of @ex:cmpl-cauchy-examples). In the other direction, $(0, 1)$ is not complete with the usual metric, and @exr:cmpl-open-interval gives an equivalent metric on $(0, 1)$ for which it is complete.

So completeness is a property of the metric, and the open sets do not decide it. G1 calls a property that depends only on the open sets a topological property, and completeness is not one. Comparable metrics, however, have the same Cauchy sequences and the same convergent sequences. So if $d$ and $d'$ satisfy @eq:ms-comparable, then $X$ is complete for $d$ exactly when it is complete for $d'$.

::: check chk:cmpl-complete
1. Which of these subsets of $\mathbb{R}$ are complete: $[1, \infty)$, $\mathbb{N}$, $\{ 1 + 1/n : n \ge 1 \}$, $\mathbb{Q} \cap [0, 1]$?
2. Is the set $\{ (x, y) : xy = 1 \}$ complete with the metric $d_2$ of the plane? Is the open disc?
3. Let $Y$ be a finite subset of a metric space. Show in two ways that $Y$ is complete.
:::
