---
title: Exercises
---

::: exercise exr:cmap-constants {level=1}
Decide which maps are contractions. For each contraction, give a contraction constant and the fixed point.

1. The map $f(x) = \tfrac12 \sin x + 1$ of $\mathbb{R}$.
2. The map $f(x) = 1/(1 + x)$ of $[0, \infty)$, and the same map on $[\tfrac12, 1]$.
3. The map $f(x, y) = (y/2, \, x/3 + 1)$ of $\mathbb{R}^2$ with the max norm.
4. The map $f(x) = \sqrt{x}$ of $[1, \infty)$, and the same map on $[0, 1]$.
:::

::: exercise exr:cmap-cosine {level=1}
Let $x_0 = 0$ and $x_{n+1} = \cos x_n$, as in @fig:cmap-opening.

1. Find $x_1, \dots, x_5$ to four places.
2. Use @eq:cmap-apriori with $L = \sin 1$ to find an $n$ with $|x_n - p| \le 10^{-6}$.
3. Use the a posteriori bound of @prop:cmap-a-posteriori to stop the iteration. Compare the two numbers of steps.
:::

::: exercise exr:cmap-neumann-matrix {level=1}
Let $T$ be the matrix with the rows $(a, b)$ and $(0, a)$, where $|a| < 1$.

1. Show by induction that $T^k$ has the rows $(a^k, \, k a^{k-1} b)$ and $(0, a^k)$.
2. Sum the Neumann series, and check that the sum is the inverse of $I - T$.
3. Let $a = \tfrac12$ and $b = 4$. Show that $\lVert T \rVert > 1$ for the max norm on $\mathbb{R}^2$, while $\sum_k \lVert T^k \rVert < \infty$. Which hypothesis of @prop:cmap-neumann holds here?
:::

::: exercise exr:cmap-jacobi-practice {level=1}
Consider the system $4x + y + z = 6$, $x + 5y + 2z = 8$, $x + 2y + 6z = 9$, with the solution $(1, 1, 1)$.

1. Find the constant $L$ of the Jacobi iteration for the max norm.
2. Do three steps of the Jacobi iteration from $0$. Compare the a priori bound, the a posteriori bound and the true error.
3. Do three steps of the method of Gauss and Seidel from $0$, where each new coordinate is used at once in the next equations.
4. Let $A$ be strictly diagonally dominant by rows, with the Jacobi constant $L$. Show that one step of the method of Gauss and Seidel is a contraction with the constant $L$ for the max norm.
:::

::: exercise exr:cmap-a-posteriori {level=2}
Let $f$ be a contraction of a complete metric space with the constant $L$, the fixed point $p$ and the iterates $x_n$.

1. Show that $d(x_n, p) \ge d(x_n, x_{n+1})/(1 + L)$.
2. Show that the a posteriori bound $L \, d(x_{n-1}, x_n)/(1 - L)$ never exceeds the a priori bound of @eq:cmap-apriori.
3. For $f(x) = Lx$ on $\mathbb{R}$ with $0 < L < 1$ and $x_0 = 1$, find $d(x_n, p)$ and the two bounds. Which bounds are exact?
:::

::: exercise exr:cmap-volterra-sine {level=2}
Consider the Volterra equation $f(t) = t - \int_0^t (t - s) f(s) \, ds$ on $[0, b]$.

1. Find the iterates $f_1$, $f_2$ and $f_3$ from $f_0 = 0$.
2. Guess the solution from the iterates, and check it.
3. Show that the equation is equivalent to $f'' = -f$ with $f(0) = 0$ and $f'(0) = 1$, for $f \in C^2[0, b]$.
:::

::: exercise exr:cmap-segment-square {level=2}
Let $S$ be the segment from $(0, 0)$ to $(1, 0)$, let $Q = [0, 1]^2$ be the unit square, and let $V$ be the set of the four corners of $Q$. Use the Euclidean distance.

1. Find $d_H(S, Q)$, $d_H(S, V)$ and $d_H(V, Q)$.
2. Find the Hausdorff distance from $Q$ to its boundary.
3. Show that $d_H(A, B)$ is the smallest $\varepsilon \ge 0$ with $A \subseteq B_\varepsilon$ and $B \subseteq A_\varepsilon$.
:::

::: exercise exr:cmap-no-fixed-point {level=2}
Let $f(x) = x + 1/x$ on $X = [1, \infty)$.

1. Show that $f$ maps $X$ into itself, and that $|f(x) - f(y)| < |x - y|$ for all $x \ne y$ in $X$.
2. Show that $f$ has no fixed point. Which hypothesis of @thm:cmap-banach fails, and which hypothesis of @prop:cmap-edelstein?
3. Show that $x_n^2 \ge 2n$ for the iterates from $x_0 = 1$, so that $x_n \to \infty$.
:::

::: exercise exr:cmap-grid-constant {level=2}
This exercise proves the constant $q$ of @alg:cmap-picard. Let $K = 2L$, let $t_i = a + ih$, and let $\lVert v \rVert_K = \max_i e^{-K(t_i - a)} |v_i|$ for vectors $v = (v_0, \dots, v_m)$ of points of $\mathbb{R}^n$.

1. Show that the trapezoidal rule for $e^{Ks}$ on one cell $[t_{j-1}, t_j]$ exceeds the integral by the factor $\tfrac12 Kh \coth(\tfrac12 Kh) = Lh \coth(Lh)$.
2. Let step 5 send $y$ to $z$ and $y'$ to $z'$. Show that $\lVert z - z' \rVert_K \le q \lVert y - y' \rVert_K$ with $q = \tfrac12 Lh \coth(Lh)$.
3. Show that $q \to \tfrac12$ as $h \to 0$, and that $q < 0.55$ for $Lh \le \tfrac12$.
:::

::: exercise exr:cmap-ode-dependence {level=2}
Let $P$ be a compact metric space, and let $f \colon [a, b] \times \mathbb{R}^n \times P \to \mathbb{R}^n$ be continuous. Let $|f(t, y, \mu) - f(t, z, \mu)| \le L |y - z|$ for all $t$, $y$, $z$ and $\mu$. Let $y_\mu$ be the solution of $y' = f(t, y, \mu)$, $y(a) = y_0$.

1. For a fixed $y \in C([a, b], \mathbb{R}^n)$, show that $\mu \mapsto \Phi_\mu y$ is continuous for the max norm, where $\Phi_\mu$ is the Picard operator of $f(\cdot, \cdot, \mu)$.
2. Use @prop:cmap-parameter to show that $\mu \mapsto y_\mu$ is continuous from $P$ to $C([a, b], \mathbb{R}^n)$.
3. For $y' = \mu y$, $y(0) = 1$ on $[0, 1]$ with $P = [0, 1]$, show that @thm:cmap-dependence does not apply as stated. Bound $|y_\mu(t) - y_\nu(t)|$ directly.
:::

::: exercise exr:cmap-ifs-compute {level=2 compute=true}
1. Write programs for @alg:cmap-chaos-game and @alg:cmap-set-iteration, and draw the Sierpiński triangle and the fern with both.
2. Run the set iteration for the Sierpiński triangle with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$ on grids of $2^k \times 2^k$ pixels. Count the pixels of the result, first from the full grid and then from one pixel.
3. For the fern on a grid of $98 \times 200$ pixels, mark the points of the chaos game and then run the set iteration from them. Compare the numbers of pixels.
:::

::: exercise exr:cmap-lean {level=2 lean=true}
State these facts in Lean 4 with Mathlib. Mathlib writes `ContractingWith K f` for a contraction $f$ with the constant $K$, where $K$ has the type `NNReal`.

1. A contraction of a nonempty complete metric space has a fixed point, `ContractingWith.fixedPoint f hf`, and it is the only fixed point.
2. The a priori bound @eq:cmap-apriori.
3. For a map $g$ of $[0, 1]$ into itself with the values $\cos x$, assume a proof of `ContractingWith K g`, and deduce that $\cos p = p$ for exactly one $p \in [0, 1]$.
4. In a complete normed ring, $(1 - x) \sum_k x^k = 1$ when $\lVert x \rVert < 1$.
:::

::: lean exr:cmap-lean
:::

::: exercise exr:cmap-power-contraction {level=3}
Let $X$ be a nonempty complete metric space, and let $f \colon X \to X$ be a map such that $f^m$ is a contraction for some $m \ge 1$.

1. Show that $f$ has exactly one fixed point $p$. Hint: show that $f$ maps the fixed point of $f^m$ to a fixed point of $f^m$.
2. Show that $f^n(x_0) \to p$ for each $x_0 \in X$.
3. For the Picard operator of @thm:cmap-picard-lindelof, show that $\lVert \Phi^m y - \Phi^m z \rVert_\infty \le \dfrac{(L(b - a))^m}{m!} \lVert y - z \rVert_\infty$. Deduce the theorem with the max norm in place of the weighted norm.
:::

::: exercise exr:cmap-attractor-points {level=3}
Let $F$ be the attractor of an iterated function system $f_1, \dots, f_m$ with the constant $L$. For each word $w = i_1 \cdots i_k$ let $f_w = f_{i_1} \circ \cdots \circ f_{i_k}$, and let $p_w$ be the fixed point of $f_w$.

1. Show that $f_w$ is a contraction with the constant $L^k$, and that $p_w \in F$.
2. Show that $F$ is the union of the sets $f_w(F)$ over the words of length $k$, and that each of them has the diameter at most $L^k \operatorname{diam} F$.
3. Deduce that $F$ is the closure of the set of the points $p_w$.
4. Find the points $p_w$ for the system $x/2$, $x/2 + \tfrac12$ on $\mathbb{R}$.
:::

::: exercise exr:cmap-cantor-ifs {level=3}
Let $f_1(x) = x/3$ and $f_2(x) = x/3 + \tfrac23$ on $\mathbb{R}$, and let $C$ be the Cantor set with the stages $C_n$.

1. Use the ternary digits of @prop:cpt-cantor-digits to show that $f_1(C) \cup f_2(C) = C$. Deduce that $C$ is the attractor of the system.
2. Show that $H^n([0, 1]) = C_n$, and compare @thm:cmap-hutchinson with @ex:cmap-hausdorff-cantor.
3. Describe the attractor of the system $x/4$, $x/4 + \tfrac34$ by the digits of its points in base $4$, and compare it with the set $D$ of @exr:cpt-box-dimension.
:::

::: exercise exr:cmap-edelstein-iterates {level=3}
Let $X$, $f$ and $p$ be as in @prop:cmap-edelstein, and let $x_n = f^n(x_0)$.

1. Show that the sequence $d(x_n, p)$ decreases, and let $r$ be its limit.
2. Let a subsequence $x_{n_k}$ converge to $q$. Show that $d(q, p) = r$ and $d(f(q), p) = r$.
3. Deduce that $r = 0$, so that $x_n \to p$.
4. For $f = \sin$ on $[0, 1]$, show that no number $L < 1$ is a contraction constant of $f$ on $[0, 1]$.
:::

::: exercise exr:cmap-bielecki {level=4 source=bielecki1956}
Let $k$ be continuous on $\Delta \times \mathbb{R}$, where $\Delta = \{ (t, s) : a \le s \le t \le b \}$, with $|k(t, s, u) - k(t, s, v)| \le L |u - v|$. Let $g \in C[a, b]$, and consider the nonlinear Volterra equation
$$ f(t) = g(t) + \int_a^t k(t, s, f(s)) \, ds . $$

1. Show that the right side $Ff$ is a continuous function for each $f \in C[a, b]$.
2. Show that $F$ is a contraction with the constant $\tfrac12$ for the norm $\lVert \cdot \rVert_K$ with $K = 2L$. Deduce that the equation has exactly one solution in $C[a, b]$.
3. Show that $f(t) = t + \int_0^t e^{s - t} \arctan f(s) \, ds$ has exactly one continuous solution on $[0, b]$ for each $b > 0$.
4. Show that @thm:cmap-picard-lindelof for $n = 1$ is a case of part 2.
:::

::: exercise exr:cmap-self-similar {level=4 source=hutchinson1981}
Let $f_1, \dots, f_m$ be similarities of $\mathbb{R}^n$ with the ratios $r_1, \dots, r_m$ in $(0, 1)$, so that $|f_i(x) - f_i(y)| = r_i |x - y|$.

1. Show that there is exactly one number $s \ge 0$ with $r_1^s + \cdots + r_m^s = 1$. It is the similarity dimension of the system.
2. Find $s$ for the Cantor set, for the Sierpiński triangle, for the four maps of ratio $\tfrac13$ of the curve of Koch, and for the ratios $\tfrac12$ and $\tfrac14$.
3. Let $F$ be the Sierpiński triangle with the corners $(0, 0)$, $(1, 0)$ and $(0, 1)$, and let $N(s)$ be the least number of squares of side $s$ that cover $F$. Show that $3^k/4 \le N(2^{-k}) \le 3^k$. Deduce that the box-counting dimension of $F$ equals its similarity dimension.
4. Find the similarity dimension and the attractor of the system $x/2$, $x/2 + \tfrac14$, $x/2 + \tfrac12$ on $\mathbb{R}$. Why do the two dimensions differ here?
:::
