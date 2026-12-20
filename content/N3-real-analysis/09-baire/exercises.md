---
title: Exercises
---

::: exercise exr:baire-nowhere-dense-sets {level=1}
Decide which sets are nowhere dense in the given space.

1. The set $\{ 1/n : n \ge 1 \} \cup \{ 0 \}$ in $\mathbb{R}$.
2. The set $\mathbb{Q} \cap [0, 1]$ in $\mathbb{R}$.
3. The set of the numbers in $[0, 1]$ with a decimal expansion that has no digit $5$, in $\mathbb{R}$.
4. The graph $\{ (x, f(x)) : x \in \mathbb{R} \}$ of a continuous function $f \colon \mathbb{R} \to \mathbb{R}$, in $\mathbb{R}^2$.
5. The unit circle $\{ (x, y) : x^2 + y^2 = 1 \}$, in $\mathbb{R}^2$ and in itself.
:::

::: exercise exr:baire-meagre-sets {level=1}
1. Show that the union of $\mathbb{Q}$ and the Cantor set is meagre in $\mathbb{R}$. So a meagre set can be dense and uncountable.
2. Show that $[0, 1]$ is not meagre in $\mathbb{R}$.
3. Is the set $\mathbb{R} \times \{0\}$ meagre in $\mathbb{R}^2$? Is the set $\mathbb{Q} \times \mathbb{R}$ meagre in $\mathbb{R}^2$?
:::

::: exercise exr:baire-g-delta-forms {level=1}
Write each set as a countable intersection of open sets of $\mathbb{R}$, and as a countable union of closed sets of $\mathbb{R}$ where this is possible.

1. The closed interval $[0, 1]$.
2. The open interval $(0, 1)$.
3. The set $\{ 1/n : n \ge 1 \}$.
4. The set $\mathbb{R} \setminus \{ 1/n : n \ge 1 \}$.
:::

::: exercise exr:baire-continuity-points-examples {level=1}
Find the set of the points of continuity of each function $\mathbb{R} \to \mathbb{R}$, and write it as a $G_\delta$ set.

1. The function $f(x) = x \, \mathbf{1}_{\mathbb{Q}}(x)$, equal to $x$ at the rationals and $0$ at the irrationals.
2. The function equal to $\sin(1/x)$ for $x \ne 0$ and $0$ at $0$.
3. The function $\mathbf{1}_{[0, 1)}$.
:::

::: exercise exr:baire-closed-sets {level=2}
Let $X$ be a metric space.

1. Show that a closed set of $X$ is nowhere dense exactly when it has an empty interior.
2. Show that the boundary $\overline{U} \setminus U$ of an open set $U$ is nowhere dense.
3. Show that a set is nowhere dense exactly when its closure is nowhere dense, and find a set with an empty interior that is not nowhere dense.
:::

::: exercise exr:baire-real-line {level=2}
Prove without @thm:baire-category that $\mathbb{R}$ is not a countable union of nowhere dense sets $A_1, A_2, \dots$. Hint: choose closed bounded intervals $I_1 \supseteq I_2 \supseteq \cdots$ of positive length with $I_n \cap A_n = \varnothing$, and use the nested interval property (@prop:reals-nested-intervals).
:::

::: exercise exr:baire-irrationals {level=2}
1. Show that the set $\mathbb{R} \setminus \mathbb{Q}$ is a $G_\delta$ set, and that it is not an $F_\sigma$ set.
2. Show that the set $\{ x \in \mathbb{R} : x \sqrt 2 \notin \mathbb{Q} \}$ is a dense $G_\delta$ set.
3. Show that a countable dense set of a nonempty complete metric space without isolated points is not a $G_\delta$ set.
:::

::: exercise exr:baire-dense-g-delta {level=2}
Let $X$ be a nonempty complete metric space without isolated points, and let $G$ be a dense $G_\delta$ set of $X$.

1. Show that $G$ is uncountable. Hint: if $G = \{ g_1, g_2, \dots \}$, intersect $G$ with the dense open sets $X \setminus \{g_n\}$.
2. Show that the intersection of two dense $G_\delta$ sets of $X$ is a dense $G_\delta$ set.
3. Deduce that no $G_\delta$ subset of $\mathbb{R}$ is both dense and countable, and that the intersection of each open interval with a dense $G_\delta$ set of $\mathbb{R}$ is uncountable.
:::

::: exercise exr:baire-quotients-compute {level=2 compute=true}
Use a program for @alg:baire-difference-quotients, such as the package `examples/N3/weierstrass`.

1. Compute $Q_k$ for $k = 4, \dots, 40$ for Weierstrass's function with $a = \tfrac12$ and $b = 3$, and with $a = \tfrac12$ and $b = 13$, at the dyadic point nearest to $\tfrac13$ with $46$ binary digits. Find the slopes of $\log_2 Q_k$, and compare them with $1 - \log 2/\log b$.
2. Compute $Q_k$ for Takagi's function at $0$ and at $\tfrac{3}{10}$, rounded to a dyadic point. Explain the growth at $0$ by the slopes $D_n = n$ of N1.
3. Compute $Q_k$ for $f(x) = x^2$ at $\tfrac12$, and explain why the values stop agreeing with $1 + 2^{-k}$ for large $k$.
:::

::: exercise exr:baire-lean {level=2 lean=true}
State these facts in Lean 4 with Mathlib. Mathlib writes `Dense s`, `IsOpen s` and `IsGδ s`, and `BaireSpace X` for a Baire space.

1. In a complete metric space, the intersection of a sequence of dense open sets is dense.
2. The set of the irrational numbers is a $G_\delta$ set of $\mathbb{R}$.
3. The set of the points where a function $f \colon \mathbb{R} \to \mathbb{R}$ is continuous is a $G_\delta$ set.
4. The uniform boundedness principle, part 1 of @thm:baire-uniform-boundedness.
:::

::: lean exr:baire-lean
:::

::: exercise exr:baire-hamel {level=3}
A Hamel basis of a vector space $V$ is a set $B$ such that each vector of $V$ is a finite linear combination of the vectors of $B$ in exactly one way.

1. Let $V$ be a Banach space with a countable Hamel basis $e_1, e_2, \dots$. Show that the span $V_n$ of $e_1, \dots, e_n$ is closed with an empty interior. Hint: use @cor:nsp-finite-dim, and show that a subspace that contains a ball is the whole space.
2. Deduce that a Banach space with a countable Hamel basis has finite dimension.
3. Deduce that the space of the polynomials has no norm that makes it a Banach space.
:::

::: exercise exr:baire-monotone {level=3}
Let $M_{c,d}$ be the set of the functions $f \in C[0, 1]$ that are increasing on $[c, d]$, for rational $c < d$ in $[0, 1]$.

1. Show that $M_{c,d}$ is closed in $C[0, 1]$.
2. Show that $M_{c,d}$ has an empty interior. Hint: add a small sawtooth with steep slopes.
3. Deduce that the functions in $C[0, 1]$ that are monotone on some interval form a meagre set.
:::

::: exercise exr:baire-c-one-meagre {level=3}
Let $C^1[0, 1]$ be the set of the functions in $C[0, 1]$ with a continuous derivative on $[0, 1]$, one-sided at the ends.

1. For $n \ge 1$, show that the set $L_n$ of the functions with $|f(t) - f(s)| \le n |t - s|$ for all $s, t$ is closed with an empty interior in $C[0, 1]$.
2. Deduce that $C^1[0, 1]$ is meagre in $C[0, 1]$, without @thm:baire-nowhere-differentiable.
3. Is $C^1[0, 1]$ dense in $C[0, 1]$?
:::

::: exercise exr:baire-smooth {level=3}
Let $f \colon \mathbb{R} \to \mathbb{R}$ have derivatives of all orders, and suppose that for each $x$ there is an $n \ge 0$ with $f^{(n)}(x) = 0$.

1. Show that the sets $A_n = \{ x : f^{(n)}(x) = 0 \}$ are closed and cover $\mathbb{R}$.
2. Deduce that $f$ agrees with a polynomial on some interval of positive length.
3. Show that the polynomial pieces are dense: each open interval contains an interval on which $f$ is a polynomial.
:::

::: exercise exr:baire-one-sided {level=4 source=banach1931}
Let $R_n$ be the set of the functions $f \in C[0, 1]$ for which some $x \in [0, 1 - \tfrac1n]$ satisfies $|f(x + h) - f(x)| \le n h$ for all $h \in (0, \tfrac1n]$.

1. Show that $R_n$ is closed and has an empty interior.
2. Show that each function with a finite right derivative at some point of $[0, 1)$ lies in some $R_n$.
3. Deduce that the functions with a finite right derivative at no point of $[0, 1)$ form a residual set of $C[0, 1]$.
:::

::: exercise exr:baire-holder {level=4 source=hardy1916}
Let $0 < a < 1$ and $b > 1$ with $ab > 1$, let $W$ be the function of @eq:baire-weierstrass, and let $\alpha = \log(1/a)/\log b$, so that $0 < \alpha < 1$.

1. Show that $|W(x + h) - W(x)| \le C |h|^\alpha$ for all $x$ and all $h$ with $0 < |h| \le 1$, with a constant $C$. Hint: split the series at the $m$ with $b^{-m} \le |h| < b^{1-m}$, and use the mean value theorem for the terms with $k < m$.
2. Let $b$ be an odd integer with $ab > 1 + \tfrac{3\pi}{2}$. Use the points $y_m$ of the proof of @prop:baire-weierstrass-function to show that for no $x$ and no $\beta > \alpha$ is there a bound $|W(t) - W(x)| \le C |t - x|^\beta$ for all $t$ near $x$.
:::

::: exercise exr:baire-class-one-closed {level=4 source=baire1899}
Let $X$ be a complete metric space and let $f \colon X \to \mathbb{R}$.

1. Let $f$ be of Baire class one. Show that for each nonempty closed set $F \subseteq X$, the restriction of $f$ to $F$ has a point of continuity.
2. Let $E$ be the set of the ends of the intervals that make up the stages $C_n$ of the Cantor set. Show that $\mathbf{1}_E$ is not of Baire class one on $\mathbb{R}$.
3. Baire proved the converse of part 1 for $X = \mathbb{R}$. Use it to show that Thomae's function is of Baire class one.
:::
