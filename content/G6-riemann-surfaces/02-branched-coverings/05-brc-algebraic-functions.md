---
title: The Riemann surface of an algebraic function
---

An equation $F(x, y) = 0$ makes $y$ a many-valued function of $x$. N5 continued function elements along paths and pictured the result as a surface over the plane (@sec:gz-monodromy). This section builds that surface for an algebraic function, and closes it up to a compact Riemann surface on which $x$ and $y$ are meromorphic. It then shows that a smooth plane curve is connected, and finds its genus.

## The covering over the good points

Let
$$ F(x, y) = a_0(x) y^n + a_1(x) y^{n-1} + \dots + a_n(x) $$ {#eq:brc-algebraic}
be irreducible in $\mathbb{C}[x, y]$, with $n \ge 1$ and $a_0 \ne 0$. Then $F$ is primitive as a polynomial in $y$ over $\mathbb{C}[x]$, so it is irreducible in $\mathbb{C}(x)[y]$ (@prop:pring-irreducible-over-fraction-field). The derivative $F_y$ is not $0$ and has smaller degree in $y$, so $F$ and $F_y$ have no common factor in $\mathbb{C}(x)[y]$. By the Euclidean algorithm in $\mathbb{C}(x)[y]$ (@prop:ufd-pid-bezout), after clearing denominators,
$$ A F + B F_y = D(x) $$ {#eq:brc-discriminant}
for some $A, B \in \mathbb{C}[x, y]$ and a nonzero $D \in \mathbb{C}[x]$, which plays the part of the discriminant. Let $S$ be the set of the zeros of $a_0$ and of the points $x_0$ where $F(x_0, y)$ and $F_y(x_0, y)$ have a common root. By @eq:brc-discriminant, such an $x_0$ is a zero of $D$, so $S$ is finite. For $x_0 \notin S$, the polynomial $F(x_0, y)$ has degree $n$ and $n$ simple roots.

Let $X_0$ be the set of the points $(x, y) \in \mathbb{C}^2$ with $F(x, y) = 0$ and $x \notin S$. Since $F_y \ne 0$ on $X_0$, it is a Riemann surface with the chart $x$ near each point, as in @thm:rsurf-affine-curve. Near each root $y_j$ of $F(x_0, y)$, the implicit function theorem gives a holomorphic function $y_j(x)$ on a disc $\Delta$ round $x_0$, with $y_j(x_0) = y_j$. For $\Delta$ small, the $n$ values $y_j(x)$ are distinct roots of $F(x, y)$ for each $x \in \Delta$, so they are all its roots. Thus $x^{-1}(\Delta)$ is the disjoint union of the $n$ graphs of the $y_j$, and $x \colon X_0 \to \mathbb{C} \setminus S$ is a covering map with $n$ sheets.

Each pair $(y_j, \Delta)$ is a function element (@def:gz-function-element). A path in $X_0$ lies over a path in $\mathbb{C} \setminus S$, and the elements along it form an analytic continuation along that path (@def:gz-continuation-path). So the lifts of paths of @cor:covr-path-lifting are the continuations of the root $y$, and the monodromy theorem (@thm:gz-monodromy) is the statement that homotopic paths have the same lift.

## Filling the punctures

Over a small punctured disc round a point of $S$ or round $\infty$, the covering is a union of the coverings $t \mapsto t^k$, by a fact about the coverings of a punctured disc.

The punctured disc $D^\ast = \{ 0 < |w| < \delta \}$ has the fundamental group $\mathbb{Z}$, and $\mathbb{Z}$ has one subgroup of index $k$, namely $k \mathbb{Z}$. The map $t \mapsto t^k$ from $\{ 0 < |t| < \delta^{1/k} \}$ to $D^\ast$ is a connected covering with $k$ sheets, as in @ex:covr-sheets-examples. By @thm:covr-classification, each connected covering of $D^\ast$ with $k$ sheets is isomorphic to it. If the covering is a holomorphic local homeomorphism, the isomorphism $t$ is holomorphic, since locally $t$ is a branch of $w^{1/k}$ composed with the covering map.

::: theorem thm:brc-algebraic-function (The surface of an algebraic function) {lean="none: Mathlib does not build a compact Riemann surface by gluing discs over the branch points and over infinity"}
Let $F$ be as in @eq:brc-algebraic, irreducible. There is a compact Riemann surface $X$ that contains $X_0$ as an open set with a finite complement, such that $x$ and $y$ extend to meromorphic functions on $X$ with $F(x, y) = 0$. The function $x \colon X \to \mathbb{P}^1$ has degree $n$, and its branch points lie in $S \cup \{ \infty \}$.
:::

::: proof
*Connectedness.* Let $X_1$ be a component of $X_0$. It is open and closed, so $x$ restricts to a covering $X_1 \to \mathbb{C} \setminus S$, with some number $k$ of sheets (@lem:covr-sheets-constant). Let $c_1, \dots, c_k$ be the elementary symmetric functions of the $k$ values of $y$ over $x$ in $X_1$. They are holomorphic on $\mathbb{C} \setminus S$, since locally they are polynomials in $k$ of the functions $y_j$. A root of $F(x, y)$ with $|y| \ge 1$ satisfies $|y| \le \sum_{i \ge 1} |a_i(x) / a_0(x)|$, from dividing @eq:brc-algebraic by $a_0 y^{n-1}$. So each root grows at most like a power of $|x - s|^{-1}$ near $s \in S$, and like a power of $|x|$ near $\infty$, and so do the $c_j$. By @thm:laur-riemann-removable, applied to $(x - s)^N c_j$, the $c_j$ are meromorphic on $\mathbb{P}^1$, so they are rational (@thm:laur-rational). The polynomial $P = y^k - c_1 y^{k-1} + \dots \pm c_k$ in $\mathbb{C}(x)[y]$ has $k$ distinct roots for each $x \notin S$, all of them roots of $F$. So the remainder of $F$ on division by $P$ vanishes, and $P$ divides $F$ in $\mathbb{C}(x)[y]$. Since $F$ is irreducible there, $k = n$ and $X_1 = X_0$.

*Charts at the new points.* Let $s \in S \cup \{ \infty \}$, let $w = x - s$, or $w = 1/x$ if $s = \infty$, and let $D^\ast$ be a punctured disc $0 < |w| < \delta$ with no point of $S$. The preimage of $D^\ast$ in $X_0$ is a covering with $n$ sheets, so it has finitely many components, with $k_1, \dots, k_r$ sheets and $k_1 + \dots + k_r = n$. By that fact, each component has a holomorphic coordinate $t$ with $w = t^{k_i}$ and $0 < |t| < \delta^{1/k_i}$. Add one point to each component, at $t = 0$, with the chart $t$. Do this for each $s$. The result $X$ has a holomorphic atlas, since the new charts agree with the old ones away from $t = 0$. It is Hausdorff: the continuous map $x$ separates points with different values of $x$, and two new points over one $s$ lie in disjoint components.

*Compactness.* Remove from $\mathbb{P}^1$ open discs round the points of $S \cup \{ \infty \}$, and call the rest $K$. Then $K$ is covered by finitely many closed discs, each inside an evenly covered disc, so $x^{-1}(K)$ is a finite union of closed discs and is compact. The rest of $X$ lies in finitely many closed discs $|t| \le r$. So $X$ is compact, and it is connected because $X_0$ is dense in it.

*The functions.* In the chart $t$ at a new point, $x = s + t^{k_i}$, or $x = t^{-k_i}$ if $s = \infty$, so $x$ is meromorphic with $e = k_i$. The bound on the roots gives $|y| \le C |t|^{-M}$ near $t = 0$ for some $C$ and $M$, so $t^M y$ is bounded and $y$ has at most a pole at $t = 0$ (@thm:laur-riemann-removable). The meromorphic function $F(x, y)$ vanishes on the dense set $X_0$, so it is $0$. Over $\mathbb{C} \setminus S$ the fibres of $x$ have $n$ points with $e = 1$, so $\deg x = n$.
:::

::: definition def:brc-algebraic-function (Riemann surface of an algebraic function) {lean="none: the definition uses the surface that the theorem on algebraic functions builds, which Mathlib does not have"}
The surface $X$ of @thm:brc-algebraic-function, with the functions $x$ and $y$, is the **Riemann surface of an algebraic function** $y$ of $x$ defined by $F(x, y) = 0$.
:::

It is unique up to a biholomorphic map that preserves $x$ and $y$. This keeps the promise of N5, Chapter 12. The surface of $y^2 = x^5 - 1$ is the surface of Section 2.1, with $S$ the five fifth roots of unity and one point over $\infty$.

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

## Plane curves

::: proposition prop:brc-plane-curve-genus (Genus of a plane curve) {lean="none: the proof needs the Riemann-Hurwitz formula and the genus of a compact surface, which Mathlib does not have"}
A smooth plane curve $C \subset \mathbb{P}^2$ of degree $d \ge 1$ is connected, and it has genus $(d - 1)(d - 2)/2$.
:::

::: proof
Let $F$ be the homogeneous polynomial of $C$. A linear change of coordinates is an automorphism of $\mathbb{P}^2$, and it maps $C$ biholomorphically onto a smooth plane curve of the same degree. So we may take a point $O \notin C$ to be $(0 : 1 : 0)$, and then the coefficient $F(0, 1, 0)$ of $y^d$ is not $0$. The map $\pi(x : y : z) = (x : z)$ is defined on $C$, since $O \notin C$, and it is holomorphic as in Section 2.1.

*Connectedness.* By @exr:rsurf-irreducible, $F$ is irreducible. Since $F(0, 1, 0) \ne 0$, $z$ does not divide $F$, so $f(x, y) = F(x, y, 1)$ is irreducible, of degree $d$ in $y$ with a constant leading coefficient. By the connectedness step of the proof of @thm:brc-algebraic-function, the points of $C$ over $\mathbb{C} \setminus S$ form a connected set $X_0$. The rest of $C$ is finitely many finite fibres of $\pi$, and $C$ has no isolated points. So $X_0$ is dense, and $C$ is connected.

*Local form.* In the chart $z = 1$, let $p = (x_0, y_0)$ lie on $C$. Where $f_y(p) \ne 0$, $x$ is a chart and $e_p = 1$. Where $f_y(p) = 0$, smoothness gives $f_x(p) \ne 0$, so $y$ is a chart, and $x = x_0 + \varphi(y)$ with $e_p = \operatorname{ord}_{y_0} \varphi$. Differentiating $f(x_0 + \varphi(y), y) = 0$ gives
$$ f_y = -f_x \, \varphi'(y) \quad \text{on } C \text{ near } p . $$ {#eq:brc-polar}
So in both cases $f_y$, as a function on $C$, has a zero of order $e_p - 1$ at $p$. In particular $p$ is not a ramification point exactly when $y_0$ is a simple root of $f(x_0, t)$. The chart $x = 1$ gives the same with $z$ in place of $x$.

*Counting.* Since $\pi$ has finitely many branch points, we may change the coordinates $x, z$ so that $(1 : 0)$ is not a branch point. Then $F(1, t, 0)$, a polynomial of degree $d$ in $t$, has $d$ simple roots, so the fibre over $(1 : 0)$ has $d$ points and $\deg \pi = d$. At each of them $F_y \ne 0$, and $z$ is a chart with a simple zero. The function $G = F_y(x, y, z) / z^{d - 1}$ is meromorphic on $C$. It equals $f_y$ where $z \ne 0$, and it has a pole of order $d - 1$ at each of the $d$ points over $(1 : 0)$. So $G$ has $d(d - 1)$ poles. For $d \ge 2$ it is nonconstant, so it has as many zeros by Section 2.2; for $d = 1$ it is a nonzero constant, with no zeros or poles. Since all ramification points lie where $z \ne 0$, they give $\sum_p (e_p - 1) = d(d - 1)$. Now @eq:brc-riemann-hurwitz gives $2g - 2 = -2d + d(d - 1)$. @exr:brc-plane-curve asks for the details.
:::

For the Fermat curve $C_d$, Section 2.1 found $n = d$ and $d$ ramification points with $e = d$, so $2g - 2 = d(-2) + d(d - 1)$, as the proposition says. The cubic has genus $1$ and the quartic genus $3$, and so has the Klein quartic $x^3 y + y^3 z + z^3 x = 0$ of @prop:rsurf-fermat-klein-smooth. Since no plane degree gives genus $2$, the surface of $y^2 = x^5 - 1$ is not a smooth plane curve.

::: check chk:brc-algebraic-functions
1. Find $S$ for $F = y^2 - x(x - 1)$, and the points of the surface over $\infty$.
2. Why is $F = y^2 - x^2$ excluded? What does the construction give for it?
3. Write the Puiseux series of the roots of $y^2 = x^3$ near $x = 0$, and the first two terms of the series of a root of $y^2 = x^5 - 1$ near $x = 1$.
:::
