---
title: The horseshoe
---

This section writes the horseshoe of @fig:hors-opening as a formula and finds the set of the points that stay in the square for all time. The answer is the product of two Cantor sets, because the map acts on the two coordinates separately: it stretches the first and contracts the second.

## Stretch, fold and lay back

@fig:hors-construction builds the map in three steps. The square is stretched by $3$ across and shrunk by $3$ up. The long rectangle is then bent in the middle, and the two ends are laid back across the square, the right end upside down.

::: figure fig:hors-construction {fig=n10-hors-construction panels=3 width=1.0}
The horseshoe in three steps. (a) The square $S$ with the strips $V_0$, $M$ and $V_1$. (b) Stretched by $3$ across and shrunk by $3$ up, to the rectangle $[0, 3] \times [0, \frac13]$. (c) Bent and laid back across $S$: $V_0$ goes onto $H_0$, $M$ onto the bend, and $V_1$ onto $H_1$, upside down. The corners $a = (0, 0)$ and $b = (1, 0)$ of $S$ are followed through the steps; $f(a) = a$ and $f(b) = (0, 1)$.
:::

::: definition def:hors-horseshoe (The horseshoe map)
Let $S = [0, 1]^2$, and cut it into the vertical strips $V_0 = [0, \frac13] \times [0, 1]$, $M = (\frac13, \frac23) \times [0, 1]$ and $V_1 = [\frac23, 1] \times [0, 1]$. The **horseshoe map** $f \colon S \to \mathbb{R}^2$ is
$$ f(x, y) = \begin{cases} \big( 3x, \ \frac13 y \big) & \text{on } V_0 , \\ \big( 1 + r \cos\theta, \ \frac12 + r \sin\theta \big) , \quad \theta = 3\pi (x - \frac12) , \ r = \frac12 - \frac13 y , & \text{on } M , \\ \big( 3 - 3x, \ 1 - \frac13 y \big) & \text{on } V_1 . \end{cases} $$ {#eq:hors-map}
Its invariant set $\Lambda$ is the set of the points $p \in S$ for which there is a sequence $(p_k)_{k \in \mathbb{Z}}$ of points of $S$ with $p_0 = p$ and $f(p_k) = p_{k+1}$ for all $k$.
:::

The three formulas agree where the strips meet. At $x = \frac13$ the angle is $\theta = -\frac{\pi}{2}$, and the middle formula gives $(1, \frac13 y)$, which is the first formula there; at $x = \frac23$ both give $(1, 1 - \frac13 y)$. So $f$ is continuous, and it is one to one. It maps $V_0$ onto the horizontal strip $H_0 = [0, 1] \times [0, \frac13]$ and $V_1$ onto $H_1 = [0, 1] \times [\frac23, 1]$. The middle strip goes onto the half ring with the centre $(1, \frac12)$ and the radii $\frac16$ and $\frac12$. On $M$ the angle lies strictly between $-\frac{\pi}{2}$ and $\frac{\pi}{2}$, so the image lies in the half plane $x > 1$, outside $S$. Hence
$$ f(S) \cap S = H_0 \cup H_1 , \qquad f^{-1}(x, y) = \begin{cases} \big( \frac13 x, \ 3y \big) & \text{on } H_0 , \\ \big( 1 - \frac13 x, \ 3 - 3y \big) & \text{on } H_1 . \end{cases} $$ {#eq:hors-inverse}
On $V_0$ the derivative is the diagonal matrix with the entries $3$ and $\frac13$, and on $V_1$ the one with $-3$ and $-\frac13$. Both have the determinant $1$.

The map is not differentiable on the lines $x = \frac13$ and $x = \frac23$, where the bend meets the straight pieces. A smooth bend that keeps the affine formulas on the wider strips $x \le \frac13 + \epsilon$ and $x \ge \frac23 - \epsilon$, whose extra parts $f$ sends to the right of $x = 1$, removes the corners. Then $f$ extends to a diffeomorphism of the plane. Nothing below depends on the bend, since the points that matter never enter $M$.

The fixed points are found strip by strip. On $V_0$ the equations $3x = x$ and $\frac13 y = y$ give $(0, 0)$. On $V_1$ the equations $3 - 3x = x$ and $1 - \frac13 y = y$ give $(\frac34, \frac34)$. The bend has no fixed point, since its image lies outside $S$.

## One coordinate at a time

Let $T$ be the tent map of slope $3$ on $[0, \frac13] \cup [\frac23, 1]$:
$$ T(t) = 3t \quad (0 \le t \le \tfrac13) , \qquad T(t) = 3 - 3t \quad (\tfrac23 \le t \le 1) . $$ {#eq:hors-tent}
By @eq:hors-map, the first coordinate of $f(x, y)$ is $T(x)$ for every point of $V_0 \cup V_1$, whatever $y$ is. By @eq:hors-inverse, the second coordinate of $f^{-1}(x, y)$ is $T(y)$ for every point of $H_0 \cup H_1$. So the future of a point is decided by its first coordinate and its past by its second.

Let $K_n$ be the set of the $t \in [0, 1]$ with $T^k(t) \in [0, \frac13] \cup [\frac23, 1]$ for $0 \le k < n$. Then $K_n = C_n$, the $n$-th stage of the Cantor set of @def:cpt-cantor-set. Indeed $K_0 = [0, 1] = C_0$. A point $t$ lies in $K_{n+1}$ when $t \le \frac13$ and $3t \in K_n$, or $t \ge \frac23$ and $3 - 3t \in K_n$, so
$$ K_{n+1} = \tfrac13 K_n \cup \big( 1 - \tfrac13 K_n \big) . $$
Each $C_n$ is symmetric under $t \mapsto 1 - t$, by induction from @eq:cpt-cantor-step. So $1 - \frac13 C_n = \frac23 + \frac13 (1 - C_n) = \frac23 + \frac13 C_n$, and by induction $K_n = C_n$ for all $n$.

::: proposition prop:hors-product-cantor (The invariant set of the horseshoe)
Let $C$ be the Cantor set.

1. A point $p = (x, y)$ of $S$ has $f^k(p) \in S$ for all $k \ge 0$ exactly when $x \in C$. Then $f^k(p) \in V_0 \cup V_1$ for all $k \ge 0$.
2. A point $p = (x, y)$ of $S$ has a backward orbit in $S$, points $p_{-k} \in S$ with $p_0 = p$ and $f(p_{-k-1}) = p_{-k}$ for all $k \ge 0$, exactly when $y \in C$.
3. $\Lambda = C \times C$. It is compact, $f(\Lambda) = \Lambda$, and $\Lambda$ is homeomorphic to $C$.
:::

::: proof
1. Since $f(M)$ misses $S$, the point $f^{k+1}(p)$ can lie in $S$ only if $f^k(p)$ lies in $V_0 \cup V_1$. While the orbit stays in $V_0 \cup V_1$, the first coordinate of $f^k(p)$ is $T^k(x)$. So $f^k(p) \in S$ for $k \le n$ exactly when $x \in K_n = C_n$, and the orbit stays in $S$ forever exactly when $x \in \bigcap_n C_n = C$.
2. A point of $S$ has a preimage in $S$ exactly when it lies in $f(S) \cap S = H_0 \cup H_1$, and then the preimage is unique, given by @eq:hors-inverse, with the second coordinate $T(y)$. The point lies in $H_0 \cup H_1$ exactly when $y \in [0, \frac13] \cup [\frac23, 1]$. The argument of part 1, with $y$ and $f^{-1}$, gives the claim.
3. By parts 1 and 2, $\Lambda = C \times C$, which is compact since $C$ is (@thm:cpt-cantor-set). If $(p_k)$ is a sequence for $p$ in @def:hors-horseshoe, then $(p_{k+1})$ is one for $f(p)$ and $(p_{k-1})$ one for $p_{-1}$, with $f(p_{-1}) = p$. So $f(\Lambda) = \Lambda$. Finally $C$ is homeomorphic to $\Sigma_2$ by @prop:symb-cantor, and $\Sigma_2 \times \Sigma_2$ is homeomorphic to $\Sigma_2$ by the map that interleaves two sequences, $(s, t) \mapsto s_0 t_0 s_1 t_1 \ldots$. So $\Lambda$ is homeomorphic to $C$.
:::

@fig:hors-cantor-product draws the fourth stage $C_4 \times C_4$ with a few periodic orbits. The fixed points $(0, 0)$ and $(\frac34, \frac34)$ lie in $\Lambda$, since $\frac34 = 0.2020\ldots$ in base $3$ has only the digits $0$ and $2$ (@prop:cpt-cantor-digits). The next section finds all the periodic points from their codes.

::: figure fig:hors-cantor-product {fig=n10-hors-cantor-product panels=1 width=0.9}
The invariant set $\Lambda = C \times C$ of the horseshoe, drawn as the $256$ squares of $C_4 \times C_4$, with $C_4$ on both axes. Marked are the fixed points $(0, 0)$ and $(\frac34, \frac34)$, the orbit $\{ (\frac{3}{10}, \frac{9}{10}), (\frac{9}{10}, \frac{3}{10}) \}$ of period $2$, and the two orbits of period $3$ through $(\frac{3}{28}, \frac{27}{28})$ and $(\frac{3}{13}, \frac{9}{13})$, drawn hollow.
:::

Most points of $S$ leave. The points that stay for $n$ steps forward form $C_n \times [0, 1]$, of area $(\frac23)^n$. So the set of the points whose forward orbits stay in $S$ has area $0$, and so has $\Lambda$. The horseshoe does not attract anything. It is a set of saddle type, which orbits pass near for a long time before they leave.

::: check chk:hors-horseshoe
1. Compute $f(\frac14, \frac12)$ and $f(\frac56, \frac13)$. Does $(\frac14, \frac12)$ have a preimage in $S$?
2. Show that $\frac14 \in C$, by iterating $T$. Which of the points $(\frac14, \frac14)$, $(\frac14, \frac12)$ and $(\frac12, \frac14)$ lie in $\Lambda$?
3. What is the area of the set of the points of $S$ that stay in $S$ for two steps forward and one step back?
:::
