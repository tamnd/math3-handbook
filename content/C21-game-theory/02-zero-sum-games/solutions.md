---
title: Solutions
---

## Check yourself

::: answer chk:zsum-opening
1. Box $1$; she finds him with the probability $1$. A known pure strategy can be exploited.
2. $\sum_i 1/d_i = 5$, so the value is $\frac15$, and both players use $(\frac15, \frac45)$.
:::

::: answer chk:zsum-saddle
1. The row minima are $0$ and $1$, so $\underline{v} = 1$. The column maxima are $3$ and $2$, so $\overline{v} = 2$.
2. Both values are $+\infty$, and a value must be finite.
:::

::: answer chk:zsum-minimax
1. By @eq:zsum-pure-reply, $x^{\mathsf T} A y$ is an average of the entries of $x^{\mathsf T} A$, so it is at least their minimum, which $y = e_j$ attains.
2. The points $B y + t e_i$ lie in $K$ for all $t \ge 0$, and $\langle p, B y \rangle + t p_i > 0$ for every such $t$ forces $p_i \ge 0$.
3. $y = (\frac12, \frac12)$ gives $B y = 0 \le 0$. The other case fails, since $x^{\mathsf T} B = (x_1 - x_2, x_2 - x_1)$.
:::

::: answer chk:zsum-solving
1. $x^{\mathsf T} A = (0, 0)$ and $A x = 0$, so $x$, $y = x$ and $w = 0$ satisfy @prop:zsum-equalizer, part 3. So the value is $0$ and $x$ is optimal for both.
2. The optimal $x = (\frac12, \frac12)$ gives these columns $\frac52 > 2$. By @prop:zsum-equalizer, part 2, an optimal $y$ is $0$ there.
3. $A^{\mathsf T} = -A$, so the value is $0$ by @prop:zsum-symmetric.
:::

::: answer chk:zsum-sion
1. It is $0$ at $0$, $1$ on $(0, 1]$ and $2$ on $(1, 2]$. It is lower semicontinuous, but not upper semicontinuous at $0$ or $1$. It is nondecreasing, so its upper level sets are intervals, and it is quasiconcave.
2. For the maxima, by @prop:zsum-usc (also on the sets $X'$ of the induction), and in the last step, where @prop:cpt-fip gives $x^*$.
:::

::: answer chk:zsum-square
1. No: $G_{\delta_0}(y) = y^2$ has the infimum $0 < \frac14$.
2. In the choice of $n$ with $\sum_{i \ge n} p_i < \varepsilon$. On $\{ 1, \dots, N \}$, the strategy $p = e_N$ wins or ties against everything.
:::

::: answer chk:zsum-stochastic
1. With $R = (r(i, j))$, $w^* = \mathrm{val}(R + \delta w^* J) = \mathrm{val}(R) + \delta w^*$ by @exr:zsum-affine, so $w^* = \mathrm{val}(R) / (1 - \delta)$.
2. @thm:cmap-banach needs a constant below $1$. For $\delta = 1$ and one state, $\Psi w = \mathrm{val}(R) + w$ has no fixed point when $\mathrm{val}(R) \ne 0$.
:::

::: answer chk:zsum-next
1. $i_2$ is Heads, the best reply to Heads, and $j_2$ is Tails. Then $x(2) = (1, 0)$, $y(2) = (\frac12, \frac12)$, and $f_A(2) = 0 - (-1) = 1$.
2. $\min_j x(t)^{\mathsf T} A e_j \le \mathrm{val}(A) \le \max_i e_i^{\mathsf T} A y(t)$.
:::

## Exercises

::: solution exr:zsum-find-saddle
The row minima are $-1, 0, -2$ and the column maxima are $4, 0, 3$. So $\underline{v} = \overline{v} = 0$, attained only by row $2$ and column $2$. By @prop:zsum-saddle the only saddle point is $(2, 2)$, and the value is $0$.
:::

::: solution exr:zsum-hide-four
Let $c = 1 / \sum_k (1/d_k)$ and $x_i = y_i = c / d_i$. Then $x^{\mathsf T} A = (x_j d_j)_j = c \mathbf 1^{\mathsf T}$ and $A y = c \mathbf 1$, so the value is $c$ by @prop:zsum-equalizer, part 3. For $d = (1, \frac12, \frac13, \frac14)$, $c = \frac1{10}$ and $x = y = \frac1{10} (1, 2, 3, 4)$.
:::

::: solution exr:zsum-two-by-two
Each entry fails to be a saddle point: $a > b$ or $a < c$; $b > a$ or $b < d$; $c > d$ or $c < a$; $d > c$ or $d < b$. If $a > b$, the second gives $b < d$, the fourth $d > c$, the third $c < a$, so $a, d > b, c$. If $a < c$, then $c > d$, $d < b$ and $b > a$, so $a, d < b, c$. In both cases $d - c$, $a - b$, $d - b$, $a - c$ and $D$ have the same sign, so $x, y \in \Delta_2$. Now $(x^{\mathsf T} A)_1 = (a (d - c) + c (a - b)) / D = (a d - b c) / D$, and the same for the other column and for $A y$. @prop:zsum-equalizer, part 3, gives the value. In the example $D = 7$, $\mathrm{val}(A) = \frac17$, $x = (\frac37, \frac47)$ and $y = (\frac27, \frac57)$.
:::

::: solution exr:zsum-skew
$x^{\mathsf T} A = 0$ gives $x_1 = 3 x_3$ and $x_2 = 2 x_3$, so $x = (\frac12, \frac13, \frac16)$, and then $A x = 0$ too. The value is $0$, and $x$ is optimal for both. As $x > 0$, @prop:zsum-equalizer, part 2, gives $A y = 0$ for every optimal $y$. The matrix has rank $2$, so its kernel is a line, and $y = x$. The same holds for player 1, since $x^{\mathsf T} A = -(A x)^{\mathsf T}$.
:::

::: solution exr:zsum-degenerate
$x^{\mathsf T} A = (x_1 - x_2, x_2 - x_1, 0)$, whose minimum is $-|x_1 - x_2|$. The column $e_3$ gives $A e_3 = 0$, so $\overline{v} \le 0$, and $\max_x (-|x_1 - x_2|) = 0$. So the value is $0$, and $x$ is optimal if and only if $x_1 = x_2$. In the same way $A y = (y_1 - y_2, y_2 - y_1, 0)$ is $\le 0$ exactly when $y_1 = y_2$, so $Y^*$ is the same segment.
:::

::: solution exr:zsum-envelope
For $x = (t, 1 - t)$ the columns give $4 t$, $4 - 4 t$ and $1 + t$. The minimum is $4 t$ on $[0, \frac13]$, $1 + t$ on $[\frac13, \frac35]$ and $4 - 4 t$ on $[\frac35, 1]$, with its top at $t = \frac35$. So $\mathrm{val}(A) = \frac85$ and $x = (\frac35, \frac25)$. Player 2 uses the columns $2$ and $3$: $2 y_3 = 4 y_2 + y_3$ gives $y = (0, \frac15, \frac45)$, and $A y = \frac85 \mathbf 1$.
:::

::: solution exr:zsum-blotto-four
The rows are $(4, 0), (3, 1), (2, 2), (1, 3), (0, 4)$, the columns $(3, 0), (2, 1), (1, 2), (0, 3)$, and
$$ A = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 \end{pmatrix} . $$
$x = (0, \frac12, 0, \frac12, 0)$ gives $x^{\mathsf T} A = \frac12 \mathbf 1^{\mathsf T}$, and $y = (\frac12, 0, 0, \frac12)$ gives $A y = (\frac12, \frac12, 0, \frac12, \frac12) \le \frac12 \mathbf 1$. The value is $\frac12$.
:::

::: solution exr:zsum-affine
$x^{\mathsf T} (a A + c J) y = a \, x^{\mathsf T} A y + c$. For $a > 0$ the map $s \mapsto a s + c$ is increasing, so it keeps every $\max$, $\min$ and maximizer. For $a < 0$ it exchanges them: $\mathrm{val}(-A) = -\mathrm{val}(A^{\mathsf T})$, which is not $-\mathrm{val}(A)$ in general. For $A = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$, $\mathrm{val}(A) = 1$ and $\mathrm{val}(-A) = 0$.
:::

::: solution exr:zsum-statistics
The rules "always $0$", "always $1$", "$d(X) = X$" and "$d(X) = 1 - X$" have the risks $(0, 1)$, $(1, 0)$, $(\frac14, \frac14)$ and $(\frac34, \frac34)$ at $\theta = 0, 1$. For a prior $\pi = P(\theta = 1)$ the smallest Bayes risk is $\min(\pi, 1 - \pi, \frac14)$, with the maximum $\frac14$ for $\frac14 \le \pi \le \frac34$. The rule $d(X) = X$ has the risk $\frac14$ at both $\theta$, so the value is $\frac14$. If a mixture $q$ of the four rules has both risks at most $\frac14$, the sum of the two risks gives $1 - \frac12 q_3 + \frac12 q_4 \le \frac12$, so $q_3 = 1$. The minimax rule is $d(X) = X$, and the least favorable priors are the $\pi \in [\frac14, \frac34]$.
:::

::: solution exr:zsum-concave-convex
A concave function is quasiconcave and a convex function is quasiconvex. @thm:zsum-sion gives $x^*$ with $\inf_y u(x^*, y) = v$. The same theorem for the game $(Y, X, -u(x, y))$, with $Y$ compact, gives $y^*$ with $\sup_x u(x, y^*) = v$. By @prop:zsum-saddle, $(x^*, y^*)$ is a saddle point. The function $(x - y)^2$ of @ex:zsum-square-distance is convex in $y$, and it has no saddle point, since its pure values are $0$ and $\frac14$.
:::

::: solution exr:zsum-fp-rps
With `FictitiousPlay` of `examples/C21/zerosum` and rows rock, paper, scissors, the gap at $t = 10^5$ is $211/50000 \approx 0.0042$. A line fitted to $60$ points spread evenly on the log scale from $t = 10^2$ to $10^5$ has the slope $-0.50$. So here the gap falls like $t^{-1/2}$, the rate of Karlin's conjecture, and much faster than the bound $t^{-1/4}$ from Robinson's proof for $m = n = 3$.
:::

::: solution exr:zsum-lean-inequality
Each $\min_j A_{ij}$ is at most $A_{ij}$, which is at most $\max_{i'} A_{i'j}$.
```lean
import Mathlib

theorem minimax_ineq {m n : ℕ} (A : Fin (m + 1) → Fin (n + 1) → ℝ) :
    (Finset.univ.sup' Finset.univ_nonempty fun i =>
        Finset.univ.inf' Finset.univ_nonempty fun j => A i j) ≤
      Finset.univ.inf' Finset.univ_nonempty fun j =>
        Finset.univ.sup' Finset.univ_nonempty fun i => A i j := by
  apply Finset.sup'_le
  intro i _
  apply Finset.le_inf'
  intro j _
  exact (Finset.inf'_le _ (Finset.mem_univ j)).trans
    (Finset.le_sup' (fun i => A i j) (Finset.mem_univ i))
```
:::

::: solution exr:zsum-abs-square
The value is $\frac12$. The law $\mu = \frac12 (\delta_0 + \delta_1)$ gives $G_\mu(y) = \frac12 y + \frac12 (1 - y) = \frac12$, and $y = \frac12$ gives $|x - \frac12| \le \frac12$. Both are optimal by @eq:zsum-square-reply. No other law of player 1 is optimal: $\int |x - \frac12| \, d\mu \ge \frac12$ forces $\mu$ onto $\{0, 1\}$, and then $G_\mu(0) \ge \frac12$ and $G_\mu(1) \ge \frac12$ force the masses $\frac12$. A law $\nu$ of player 2 with the mean $m$ is optimal exactly when $m = \frac12$. The function $x \mapsto \int |x - y| \, d\nu(y)$ is convex, so its largest value on $[0, 1]$ is the larger of its values $m$ at $0$ and $1 - m$ at $1$.
:::

::: solution exr:zsum-wald-finite
$u(n, j) \ge 0 \ge u(i, n)$ for all $i, j$, so $(n, n)$ is a saddle point with the value $u(n, n) = 0$. In the second game the strategies form only a part of $[0, 1]$, and the payoff has no continuous extension to $[0, 1]^2$: near $(1, 1)$ it takes the values $1$ and $-1$.
:::

::: solution exr:zsum-continuity
$|\mathrm{val}(A) - \mathrm{val}(B)| \le \lVert A - B \rVert$, so $\mathrm{val}$ is $1$-Lipschitz. For $\varepsilon > 0$, $x^{\mathsf T} A_\varepsilon = (\varepsilon x_1, 0)$ has the minimum $0 = \mathrm{val}(A_\varepsilon)$ for each $x$, so $X^* = \Delta_2$. For $\varepsilon < 0$ the minimum is $\varepsilon x_1$, so $X^* = \{ (0, 1) \}$. At $\varepsilon = 0$, $X^* = \Delta_2$, and the point $(1, 0)$ of it is far from every $X^*(A_\varepsilon)$ with $\varepsilon < 0$.
:::

::: solution exr:zsum-fictitious-limits
Let $(x(t_k), y(t_k)) \to (\bar x, \bar y)$. The map $x \mapsto \min_j x^{\mathsf T} A e_j$ is continuous, so by @prop:zsum-robinson $\min_j \bar x^{\mathsf T} A e_j = \lim_k \min_j x(t_k)^{\mathsf T} A e_j = \mathrm{val}(A)$. So $\bar x$ is optimal, by @eq:zsum-pure-reply. In the same way $\bar y$ is optimal, and @thm:zsum-minimax gives the saddle point.
:::
