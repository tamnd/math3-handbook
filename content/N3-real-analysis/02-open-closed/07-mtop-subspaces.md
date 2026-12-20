---
title: Subspaces
---

A subset $Y$ of a metric space $X$ is a metric space with the subspace metric (@def:ms-subspace-metric), so it has its own open sets. These differ from the open sets of $X$. The interval $[0, 1)$ is not open in $\mathbb{R}$, but in the space $Y = [0, 1]$ the ball $B_Y(0, \tfrac12) = [0, \tfrac12)$ about $0$ lies in $[0, 1)$, and $[0, 1)$ is open in $Y$ (@fig:mtop-relative-open).

::: definition def:mtop-relatively-open (Relatively open set)
Let $Y \subseteq X$ have the subspace metric. A set $U \subseteq Y$ is **open in** $Y$, or **relatively open** in $Y$, when it is an open set of the metric space $Y$. A set is closed in $Y$ when its complement in $Y$ is open in $Y$.
:::

::: lean def:mtop-relatively-open
:::

A ball of $Y$ is the trace on $Y$ of a ball of $X$ with the same center: $B_Y(y, r) = Y \cap B(y, r)$, since both sets contain the points of $Y$ at distance less than $r$ from $y$. This gives the open sets of $Y$ from those of $X$.

::: proposition prop:mtop-relatively-open (Open sets of a subspace)
Let $Y \subseteq X$. A set $U \subseteq Y$ is open in $Y$ exactly when $U = Y \cap V$ for some set $V$ open in $X$. A set $C \subseteq Y$ is closed in $Y$ exactly when $C = Y \cap F$ for some set $F$ closed in $X$.
:::

::: proof
If $V$ is open in $X$ and $y \in Y \cap V$, some ball $B(y, r)$ lies in $V$, so $B_Y(y, r) = Y \cap B(y, r)$ lies in $Y \cap V$. Thus $Y \cap V$ is open in $Y$. Conversely, let $U$ be open in $Y$. For each $y \in U$ choose $r_y > 0$ with $B_Y(y, r_y) \subseteq U$, and let $V$ be the union of the balls $B(y, r_y)$ of $X$. Then $V$ is open in $X$, and $Y \cap V$ is the union of the sets $Y \cap B(y, r_y) = B_Y(y, r_y)$, which is $U$.

For closed sets take complements: $Y \setminus (Y \cap V) = Y \cap (X \setminus V)$.
:::

::: lean prop:mtop-relatively-open
:::

::: figure fig:mtop-relative-open {fig=n3-mtop-relative-open width=0.8}
The interval $[0, 1)$ is open in $Y = [0, 1]$, since it is the trace on $Y$ of the open interval $(-1, 1)$ of $\mathbb{R}$. The ball of $Y$ about $0$ of radius $\tfrac12$ is $[0, \tfrac12)$, half of the ball $(-\tfrac12, \tfrac12)$ of $\mathbb{R}$.
:::

::: example ex:mtop-subspace-examples (Open and closed sets of subspaces)
1. In $Y = [0, 1]$, the set $[0, 1) = Y \cap (-1, 1)$ is open. The set $(\tfrac12, 1]$ is open in $Y$, and the set $[0, \tfrac12]$ is closed in $Y$.
2. In $Y = \mathbb{Q}$, the set $A = \{ q \in \mathbb{Q} : q^2 < 2 \}$ is open and closed. It is $\mathbb{Q} \cap (-\sqrt2, \sqrt2)$ and also $\mathbb{Q} \cap [-\sqrt2, \sqrt2]$, since $\pm\sqrt2$ are not rational. So $\mathbb{Q}$ falls into two open pieces, $A$ and its complement, and Chapter 6 says that $\mathbb{Q}$ is not connected.
3. In $Y = \mathbb{Z}$, each set $\{n\} = \mathbb{Z} \cap (n - \tfrac12, n + \tfrac12)$ is open. So each subset of $\mathbb{Z}$ is open in $\mathbb{Z}$, as in a discrete space.
:::

If $Y$ is open in $X$, then a subset of $Y$ is open in $Y$ exactly when it is open in $X$, since $Y \cap V$ is then an intersection of two open sets of $X$. In the same way, if $Y$ is closed in $X$, the sets closed in $Y$ are the sets closed in $X$ that lie in $Y$. The closure of $A \subseteq Y$ in $Y$ is $Y \cap \overline{A}$, where $\overline{A}$ is the closure in $X$. So $\mathbb{Q}$ is dense in $\mathbb{R}$, and its closure in the subspace $\mathbb{Q}$ is $\mathbb{Q}$ itself.

::: check chk:mtop-subspaces
1. Is $(0, 1]$ open in $Y = [-1, 1]$? Is it open in $Y = [0, 1]$? Is it closed in $Y = (0, 2)$?
2. Show that each set with one point is open in the subspace $\{ 1/n : n \ge 1 \}$ of $\mathbb{R}$, and that $\{0\}$ is not open in $\{0\} \cup \{ 1/n : n \ge 1 \}$.
3. In the subspace $\{ x \in \mathbb{R}^2 : x_2 = 0 \}$ of the plane, describe the open sets.
:::

## From R^n to metric spaces {#sec:mtop-link-n2 link=N2}

N2, Chapter 2 built the open sets of $\mathbb{R}^n$ from the balls. Some of its results use only the triangle inequality, and this chapter proved them in each metric space. Others use the coordinates or the completeness of $\mathbb{R}$, and they fail in some metric spaces.

The results that hold in each metric space are these. Balls are open and closed balls are closed (@prop:top-balls-open, here @prop:mtop-ball-open). The rules for unions and intersections hold (@prop:top-unions-intersections, here @thm:mtop-open-set-algebra). The interior is the largest open set inside a set, and the closure the smallest closed set around it (@prop:top-interior-closure, here @thm:mtop-closure-limits). A set is closed exactly when it contains the limits of its convergent sequences (@prop:top-closed-sequences, here @thm:mtop-closed-sequential).

The results that need $\mathbb{R}^n$ are these. Convergence of each coordinate gives convergence in the metric (@prop:coordinatewise-convergence), and $\ell^\infty$ shows that this fails with infinitely many coordinates. Each bounded sequence has a convergent subsequence (@thm:bolzano-weierstrass-rn), and the sequence $e^{(n)}$ of $\ell^\infty$ shows that this fails. Each Cauchy sequence converges (@prop:top-cauchy-complete), and this fails in $\mathbb{Q}$, as Chapter 3 shows. The closed bounded sets are the compact sets (@thm:heine-borel), and Chapter 4 shows that this fails in $\ell^\infty$ and in $C[0, 1]$. The closure of a ball is the closed ball, and @ex:mtop-discrete-closure shows that this fails in a discrete space.
