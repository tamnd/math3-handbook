---
title: Exercises
---

::: exercise exr:nfix-sperner-line {level=1}
Let $n = 1$ and $k = 4$. The grid $V_4$ has the points $(4 - j, j)$, $j = 0, \dots, 4$. List all Sperner labelings of $V_4$, count their fully labeled cells, and check that each count is odd.
:::

::: exercise exr:nfix-ivt {level=1}
Prove @thm:nfix-brouwer for $K = [0, 1]$ with @thm:intermediate-value, applied to $f(x) - x$.
:::

::: exercise exr:nfix-disc-circle {level=1}
Find a continuous map of the open unit disc of $\mathbb{R}^2$ into itself without a fixed point, and one of the unit circle into itself. Which hypothesis of @thm:nfix-brouwer fails in each case?
:::

::: exercise exr:nfix-pd-map {level=1}
In the prisoner's dilemma of Chapter 1, with the payoffs $(3, 3)$ at $(C, C)$, $(0, 5)$ at $(C, D)$, $(5, 0)$ at $(D, C)$ and $(1, 1)$ at $(D, D)$, let $p$ and $q$ be the probabilities of $C$. Compute the Nash map, and show that its only fixed point is $p = q = 0$.
:::

::: exercise exr:nfix-cube {level=2}
For a permutation $\pi$ of $\{ 1, \dots, n \}$ let $T_\pi = \{ t \in [0, 1]^n : t_{\pi(1)} \ge t_{\pi(2)} \ge \dots \ge t_{\pi(n)} \}$. Show that the $n!$ sets $T_\pi$ cover the cube, that two different ones meet only in points with two equal coordinates, and that the corners of $T_\pi$ are the chain of $(0, \pi)$.
:::

::: exercise exr:nfix-odd-count {level=2}
Let $n = 2$. For every odd $r \ge 1$, find a $k$ and a Sperner labeling of $V_k$ with exactly $r$ fully labeled cells. Hint: give the label $2$ to every point with $v_2 \ge 1$.
:::

::: exercise exr:nfix-ball-radial {level=2}
Let $P = \{ x \in \mathbb{R}^d : a_i \cdot x \le b_i , \ i = 1, \dots, r \}$ be bounded, with all $b_i > 0$, and let $p(x) = \max_i (a_i \cdot x) / b_i$.

1. Show that $p(x) > 0$ for $x \ne 0$, that $p(t x) = t p(x)$ for $t \ge 0$, and that $p$ is continuous.
2. Show that $h(x) = p(x) \, x / |x|$, with $h(0) = 0$, maps $P$ onto the closed unit ball, that it is a bijection, and that $h$ and $h^{-1}$ are continuous.
3. Derive Brouwer's theorem for the ball from Step 2 of the proof of @thm:nfix-brouwer, without the projection.
:::

::: exercise exr:nfix-continuum {level=2}
Let $S_1 = S_2 = [0, 1]$, $u_1(x, y) = -(x - y)^2$ and $u_2(x, y) = (x - y)^2$. Show that the game has no pure equilibrium. Then show that $x = \frac12$, against the mixture of $y = 0$ and $y = 1$ with the probability $\frac12$ each, is an equilibrium in the sense of @prop:nfix-glicksberg.
:::

::: exercise exr:nfix-not-uhc {level=2}
1. Let $F \colon \mathbb{R} \rightrightarrows \mathbb{R}$ be $F(x) = \{ 1/x \}$ for $x \ne 0$ and $F(0) = \{ 0 \}$. Show that $F$ has a closed graph and is not upper hemicontinuous at $0$.
2. Let $F \colon X \rightrightarrows Y$ have compact values. Show that $F$ is upper hemicontinuous at $x$ if and only if for every open $U \supseteq F(x)$ there is a $\delta > 0$ with $F(x') \subseteq U$ for all $x' \in X$ with $|x' - x| < \delta$.
:::

::: exercise exr:nfix-kakutani-convex {level=2}
Let $F \colon [0, 1] \rightrightarrows [0, 1]$ be $F(x) = \{ 1 \}$ for $x < \frac12$, $F(\frac12) = \{ 0, 1 \}$ and $F(x) = \{ 0 \}$ for $x > \frac12$. Show that $F$ has a closed graph and nonempty values, and no fixed point.
:::

::: exercise exr:nfix-door-walk-compute {level=2 compute=true}
Let $n = 2$ and
$$ f(x) = \frac{1}{1 + |x|^2} \bigl( x_0 + x_1^2 , \ x_1 + x_2^2 , \ x_2 + x_0^2 \bigr) . $$
Show that $f$ maps $\Delta_3$ into itself and fixes the center. Run @alg:nfix-door-walk with the package `examples/C21/fixedpoint` for $k = 10$, $100$ and $1000$. Report the number of steps, the cell, and $|f(x) - x|_\infty$ at its points.
:::

::: exercise exr:nfix-hex-no-draw {level=3}
Prove part 1 of @prop:nfix-gale-hex. Hint: draw the board with hexagons, and add a frame of cells: black on the left and right, white at the top and bottom. Follow the edges between a black and a white hexagon, from a corner of the frame.
:::

::: exercise exr:nfix-kkm {level=3}
Let $C_0, \dots, C_n$ be closed subsets of $\Delta_{n + 1}$ such that for each $I \subseteq \{ 0, \dots, n \}$ the convex hull of the corners $e_i$, $i \in I$, lies in $\bigcup_{i \in I} C_i$. Prove that $C_0 \cap \dots \cap C_n \ne \emptyset$. This is the KKM lemma, named after Knaster, Kuratowski and Mazurkiewicz [@knaster1929].
:::

::: exercise exr:nfix-kakutani-brouwer {level=3}
1. Derive @thm:nfix-brouwer from @thm:nfix-kakutani.
2. Derive the existence of a value and of optimal strategies in @thm:zsum-minimax from @thm:nfix-nash, applied to the bimatrix game $(A, -A)$.
:::

::: exercise exr:nfix-hex-brouwer {level=3}
Prove part 2 of @prop:nfix-gale-hex. Hint: if $f$ has no fixed point, then $|f(x) - x|_\infty \ge \varepsilon > 0$ on the square. Color a grid point black if $|f_1(x) - x_1| \ge \varepsilon$ and white if not, and look at the sign of $f_1(x) - x_1$ along a black chain.
:::

::: exercise exr:nfix-sperner-lean {level=2 lean=true}
Sperner's lemma for $n = 1$ in Lean: for $f \colon \mathbb{N} \to \mathrm{Bool}$ with $f(0) = \mathrm{false}$ and $f(n) = \mathrm{true}$, the number of $i < n$ with $f(i) \ne f(i + 1)$ is odd. Prove first, by induction on $n$, that this number is odd if and only if $f(0) \ne f(n)$.
:::
