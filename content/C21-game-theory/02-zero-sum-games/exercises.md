---
title: Exercises
---

::: exercise exr:zsum-find-saddle {level=1}
Find all saddle points of the pure game with the matrix
$$ A = \begin{pmatrix} 2 & -1 & 3 \\ 1 & 0 & 1 \\ 4 & -2 & 0 \end{pmatrix} , $$
and its value.
:::

::: exercise exr:zsum-hide-four {level=1}
Solve hide and seek with four boxes and $d = (1, \frac12, \frac13, \frac14)$. Then show that for any $d_1, \dots, d_n > 0$ the value is $1 / \sum_i (1/d_i)$, and that both players play $x_i = y_i = (1/d_i) / \sum_k (1/d_k)$.
:::

::: exercise exr:zsum-two-by-two {level=1}
Let $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ have no saddle point in pure strategies. Show that $a$ and $d$ are both larger than $b$ and $c$, or both smaller. Then show that, with $D = a + d - b - c$,
$$ \mathrm{val}(A) = \frac{a d - b c}{D} , \qquad x = \frac1D (d - c, \, a - b) , \qquad y = \frac1D (d - b, \, a - c) . $$
Use it for $a = 3$, $b = -1$, $c = -2$, $d = 1$.
:::

::: exercise exr:zsum-skew {level=1}
Solve the symmetric game
$$ A = \begin{pmatrix} 0 & 1 & -2 \\ -1 & 0 & 3 \\ 2 & -3 & 0 \end{pmatrix} . $$
Show that each player has exactly one optimal strategy.
:::

::: exercise exr:zsum-degenerate {level=2}
Let $A = \begin{pmatrix} 1 & -1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix}$. Show that $\mathrm{val}(A) = 0$ and that $X^*$ is the segment of the points $(s, s, 1 - 2 s)$ with $0 \le s \le \frac12$.
:::

::: exercise exr:zsum-envelope {level=2}
Solve $A = \begin{pmatrix} 4 & 0 & 2 \\ 0 & 4 & 1 \end{pmatrix}$ by the lower envelope.
:::

::: exercise exr:zsum-blotto-four {level=2}
Solve the Colonel Blotto game of @ex:zsum-blotto with $4$ units for A and $3$ units for B on two fields.
:::

::: exercise exr:zsum-affine {level=2}
Show that $\mathrm{val}(a A + c J) = a \, \mathrm{val}(A) + c$ for $a > 0$ and real $c$, where $J$ is the matrix of ones, and that the optimal strategies do not change. What happens for $a < 0$?
:::

::: exercise exr:zsum-statistics {level=2}
A parameter $\theta$ is $0$ or $1$. We see one $X \in \{ 0, 1 \}$ with $P(X = 1) = \frac14$ if $\theta = 0$ and $\frac34$ if $\theta = 1$. A rule $d$ guesses $\theta$ from $X$, and its risk at $\theta$ is the probability of a wrong guess. Write the four rules and their risks as a game in which nature chooses $\theta$ and the statistician chooses a rule, possibly at random. Find the value, the minimax rule and the least favorable priors, the optimal strategies of nature.
:::

::: exercise exr:zsum-concave-convex {level=2}
Let $X \subseteq \mathbb{R}^m$ and $Y \subseteq \mathbb{R}^n$ be compact and convex, and let $u$ be continuous on $X \times Y$, concave in $x$ and convex in $y$. Show with @thm:zsum-sion that $u$ has a saddle point $(x^*, y^*) \in X \times Y$. Give a continuous $u$ on $[0, 1]^2$, convex in $y$, with no saddle point.
:::

::: exercise exr:zsum-fp-rps {level=2 compute=true}
Run fictitious play in rock, paper, scissors for $10^5$ steps, with ties broken to the first strategy. Draw $f_A(t)$ against $t$ on log scales, and estimate the slope.
:::

::: exercise exr:zsum-lean-inequality {level=2 lean=true}
In Lean with Mathlib, prove the pure minimax inequality for a finite matrix: for $A \colon \mathrm{Fin}(m + 1) \to \mathrm{Fin}(n + 1) \to \mathbb{R}$, $\max_i \min_j A_{ij} \le \min_j \max_i A_{ij}$, with `Finset.sup'` and `Finset.inf'`.
:::

::: exercise exr:zsum-abs-square {level=3}
Find the value and optimal laws of the game on the square with $u(x, y) = |x - y|$.
:::

::: exercise exr:zsum-wald-finite {level=2}
Play the game of @prop:zsum-wald on $\{ 1, \dots, n \}$. Show that it has a saddle point in pure strategies and the value $0$. Then write the integer $i$ as the point $1 - 1/i$ of $[0, 1]$. Why does @prop:zsum-wald not contradict @thm:zsum-square-minimax?
:::

::: exercise exr:zsum-continuity {level=2}
Show with @prop:zsum-value-lipschitz that $\mathrm{val}$ is continuous on the $m \times n$ matrices. Then let $A_\varepsilon = \begin{pmatrix} \varepsilon & 0 \\ 0 & 0 \end{pmatrix}$. Find $X^*(A_\varepsilon)$ for $\varepsilon > 0$ and $\varepsilon < 0$, and show that $X^*$ does not depend continuously on the matrix.
:::

::: exercise exr:zsum-fictitious-limits {level=2}
Use @prop:zsum-robinson to show that every limit point $(\bar x, \bar y)$ of the sequence $(x(t), y(t))$ of fictitious play is a saddle point of the mixed game.
:::

## Talk about it

1. Hide and seek and Blotto are games of war. Where else do two sides with opposite aims meet, and is a zero-sum model fair there?
2. An optimal mixed strategy protects a player against a clever opponent. Is it also good against a careless one?
3. Fictitious play needs no knowledge of the matrix of the other player beyond the counts of his moves. Is this a good model of how people learn a game?
