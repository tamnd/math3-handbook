---
title: The Riemann surface of an algebraic function
---

An equation $F(x, y) = 0$ makes $y$ a many-valued function of $x$. N5 continued function elements along paths and pictured the result as a surface over the plane (@sec:gz-monodromy). This section builds that surface for an algebraic function, and closes it up to a compact Riemann surface on which $x$ and $y$ are meromorphic.

## The covering over the good points

Let
$$ F(x, y) = a_0(x) y^n + a_1(x) y^{n-1} + \dots + a_n(x) $$ {#eq:brc-algebraic}
be irreducible in $\mathbb{C}[x, y]$, with $n \ge 1$ and $a_0 \ne 0$. Then $F$ is primitive as a polynomial in $y$ over $\mathbb{C}[x]$, so it is irreducible in $\mathbb{C}(x)[y]$ (@prop:pring-irreducible-over-fraction-field). The derivative $F_y$ is not $0$ and has smaller degree in $y$, so $F$ and $F_y$ have no common factor in $\mathbb{C}(x)[y]$. By the Euclidean algorithm in $\mathbb{C}(x)[y]$ (@prop:ufd-pid-bezout), after clearing denominators,
$$ A F + B F_y = D(x) $$ {#eq:brc-discriminant}
for some $A, B \in \mathbb{C}[x, y]$ and a nonzero $D \in \mathbb{C}[x]$, which plays the part of the discriminant. Let $S$ be the set of the zeros of $a_0$ and of the points $x_0$ where $F(x_0, y)$ and $F_y(x_0, y)$ have a common root. By @eq:brc-discriminant, such an $x_0$ is a zero of $D$, so $S$ is finite. For $x_0 \notin S$, the polynomial $F(x_0, y)$ has degree $n$ and $n$ simple roots.

Let $X_0$ be the set of the points $(x, y) \in \mathbb{C}^2$ with $F(x, y) = 0$ and $x \notin S$. Since $F_y \ne 0$ on $X_0$, it is a Riemann surface with the chart $x$ near each point, as in Section 1.6. Near each root $y_j$ of $F(x_0, y)$, the implicit function theorem gives a holomorphic function $y_j(x)$ on a disc $\Delta$ round $x_0$, with $y_j(x_0) = y_j$. For $\Delta$ small, the $n$ values $y_j(x)$ are distinct roots of $F(x, y)$ for each $x \in \Delta$, so they are all its roots. Thus $x^{-1}(\Delta)$ is the disjoint union of the $n$ graphs of the $y_j$, and $x \colon X_0 \to \mathbb{C} \setminus S$ is a covering map with $n$ sheets.

Each pair $(y_j, \Delta)$ is a function element (@def:gz-function-element). A path in $X_0$ lies over a path in $\mathbb{C} \setminus S$, and the elements along it form an analytic continuation along that path (@def:gz-continuation-path). So the lifts of paths of @cor:covr-path-lifting are the continuations of the root $y$, and the monodromy theorem (@thm:gz-monodromy) is the statement that homotopic paths have the same lift. The surface $X_0$ is the picture of N5, made precise.

## Filling the punctures

Over a small punctured disc round a point of $S$ or round $\infty$, the covering is a union of the coverings $t \mapsto t^k$. The reason is a fact about the coverings of a punctured disc.

The punctured disc $D^\ast = \{ 0 < |w| < \delta \}$ has the fundamental group $\mathbb{Z}$, and $\mathbb{Z}$ has one subgroup of index $k$, namely $k \mathbb{Z}$. The map $t \mapsto t^k$ from $\{ 0 < |t| < \delta^{1/k} \}$ to $D^\ast$ is a connected covering with $k$ sheets, as in @ex:covr-sheets-examples. By @thm:covr-classification, each connected covering of $D^\ast$ with $k$ sheets is isomorphic to it. If the covering is a holomorphic local homeomorphism, the isomorphism $t$ is holomorphic, since locally $t$ is a branch of $w^{1/k}$ composed with the covering map.

::: theorem thm:brc-algebraic-function (The surface of an algebraic function)
Let $F$ be as in @eq:brc-algebraic, irreducible. There is a compact Riemann surface $X$ that contains $X_0$ as an open set with a finite complement, such that $x$ and $y$ extend to meromorphic functions on $X$ with $F(x, y) = 0$. The function $x \colon X \to \mathbb{P}^1$ has degree $n$, and its branch points lie in $S \cup \{ \infty \}$.
:::

::: proof
*Connectedness.* Let $X_1$ be a component of $X_0$. It is open and closed, so $x$ restricts to a covering $X_1 \to \mathbb{C} \setminus S$, with some number $k$ of sheets (@lem:covr-sheets-constant). Let $c_1, \dots, c_k$ be the elementary symmetric functions of the $k$ values of $y$ over $x$ in $X_1$. They are holomorphic on $\mathbb{C} \setminus S$, since locally they are polynomials in $k$ of the functions $y_j$. A root of $F(x, y)$ with $|y| \ge 1$ satisfies $|y| \le \sum_i |a_i(x) / a_0(x)|$, from dividing @eq:brc-algebraic by $a_0 y^{n-1}$. So each root grows at most like a power of $|x - s|^{-1}$ near $s \in S$, and like a power of $|x|$ near $\infty$, and so do the $c_j$. By @thm:laur-riemann-removable, applied to $(x - s)^N c_j$, the $c_j$ are meromorphic on $\mathbb{P}^1$, so they are rational (@thm:laur-rational). The polynomial $P = y^k - c_1 y^{k-1} + \dots \pm c_k$ in $\mathbb{C}(x)[y]$ has $k$ distinct roots for each $x \notin S$, all of them roots of $F$. So the remainder of $F$ on division by $P$ vanishes, and $P$ divides $F$ in $\mathbb{C}(x)[y]$. Since $F$ is irreducible there, $k = n$ and $X_1 = X_0$.

*Charts at the new points.* Let $s \in S \cup \{ \infty \}$, let $w = x - s$, or $w = 1/x$ if $s = \infty$, and let $D^\ast$ be a punctured disc $0 < |w| < \delta$ with no point of $S$. The preimage of $D^\ast$ in $X_0$ is a covering with $n$ sheets, so it has finitely many components, with $k_1, \dots, k_r$ sheets and $k_1 + \dots + k_r = n$. By that fact, each component has a holomorphic coordinate $t$ with $w = t^{k_i}$ and $0 < |t| < \delta^{1/k_i}$. Add one point to each component, at $t = 0$, with the chart $t$. Do this for each $s$. The result $X$ is a Hausdorff space with a holomorphic atlas, since the new charts agree with the old ones away from $t = 0$.

*Compactness.* Remove from $\mathbb{P}^1$ open discs round the points of $S \cup \{ \infty \}$, and call the rest $K$. Then $K$ is compact and is covered by finitely many evenly covered discs, so $x^{-1}(K)$ is compact. The rest of $X$ lies in finitely many closed discs $|t| \le r$. So $X$ is compact, and it is connected because $X_0$ is dense in it.

*The functions.* In the chart $t$ at a new point, $x = s + t^{k_i}$, or $x = t^{-k_i}$ if $s = \infty$, so $x$ is meromorphic with $e = k_i$. The bound on the roots gives $|y| \le C |t|^{-M}$ near $t = 0$ for some $C$ and $M$, so $t^M y$ is bounded and $y$ has at most a pole at $t = 0$ (@thm:laur-riemann-removable). The meromorphic function $F(x, y)$ vanishes on the dense set $X_0$, so it is $0$. Over $\mathbb{C} \setminus S$ the fibres of $x$ have $n$ points with $e = 1$, so $\deg x = n$.
:::

::: definition def:brc-algebraic-function (Riemann surface of an algebraic function)
The surface $X$ of @thm:brc-algebraic-function, with the functions $x$ and $y$, is the **Riemann surface of an algebraic function** $y$ of $x$ defined by $F(x, y) = 0$.
:::

It is unique up to a biholomorphic map that preserves $x$ and $y$. Over $\mathbb{C} \setminus S$ any such surface is the curve $X_0$, and the points over $S \cup \{ \infty \}$ are the ends of the components over the punctured discs. This keeps the promise of N5, Chapter 12. The surface of $y^2 = x^5 - 1$ is the surface of Section 2.1, with $S$ the five fifth roots of unity and one point over $\infty$.

## Puiseux series

Near a new point the chart $t$ satisfies $t^{k} = x - s$, and $y$ is a Laurent series in $t$ with finitely many negative terms. Writing $t = (x - s)^{1/k}$ gives
$$ y = \sum_{j \ge -M} c_j \, (x - s)^{j/k} , $$ {#eq:brc-puiseux}
a Puiseux series. The $k$ choices of the root $(x - s)^{1/k}$ give the $k$ values of $y$ near $s$ on this component, and a loop round $s$ permutes them in a $k$-cycle, as part 1 of @prop:brc-monodromy-product says.

::: example ex:brc-cusp (The curve $y^3 = x^2$)
For $F = y^3 - x^2$ the coefficient $a_0$ is $1$, and $F = F_y = 0$ only at $(0, 0)$, so $S = \{ 0 \}$. A loop round $x = 0$ multiplies $x^{2/3}$ by $e^{4 \pi i / 3}$, so it permutes the three values of $y$ in a $3$-cycle (@fig:brc-puiseux), and the preimage of a punctured disc is connected. So $X$ has one point over $0$, with the chart $t = x^{1/3}$, and there $y = t^2$. In the same way $X$ has one point over $\infty$, with $e = 3$. By @eq:brc-riemann-hurwitz, $2g - 2 = 3(-2) + 2 + 2$, so $g = 0$. Indeed $t \mapsto (t^3, t^2)$ maps $\mathbb{P}^1$ onto $X$ and is biholomorphic. The affine curve is singular at the origin, and the new point resolves the cusp.
:::

::: figure fig:brc-puiseux {fig=g6-brc-puiseux width=0.7}
The three branches of $y = x^{2/3}$ over the circle $|x| = 1$: the imaginary parts of the three values, drawn against the angle $\theta$ of $x$ from $0$ to $2 \pi$. Each branch ends where the next one starts, so one turn of $x$ permutes them cyclically.
:::

::: check chk:brc-algebraic-functions
1. Find $S$ for $F = y^2 - x(x - 1)$, and the points of the surface over $\infty$.
2. Why is $F = y^2 - x^2$ excluded? What does the construction give for it?
3. Write the Puiseux series of the roots of $y^2 = x^3$ near $x = 0$, and the first two terms of the series of a root of $y^2 = x^5 - 1$ near $x = 1$.
:::
