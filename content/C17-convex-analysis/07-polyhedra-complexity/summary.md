---
title: Summary
---

- A face of a polyhedron $P = \{ x : A x \le b \}$ is the empty set or the set of minimizers of a linear function on $P$. For nonempty $P$, each nonempty face $F$ is $F_{I(F)}$ and has the dimension $n - \operatorname{rank} A_{I(F)}$. A point of $P$ is a vertex when its tight rows have rank $n$, and two vertices are adjacent when their common tight rows have rank $n - 1$ (@def:lpcx-face, @prop:lpcx-faces). If $P$ has dimension $n$ and the system is irredundant, the rows are the facets (@prop:lpcx-facets).
- If $A x \le b$ has a solution, then $c^{\mathsf T} x \le \delta$ holds for all its solutions if and only if $c = A^{\mathsf T} y$ and $b^{\mathsf T} y \le \delta$ for some $y \ge 0$ (@thm:lpcx-affine-farkas). Let a program in standard form and its dual both have feasible points. Then an optimal pair with $x + s > 0$ exists, and the optimal partition $B$, $N$ of the variables follows (@def:lpcx-strict-complementarity, @thm:lpcx-goldman-tucker).
- For nonempty $P = \{ z : A z \le b \}$ and each $x$, $d(x, P) \le H(A) \lVert (A x - b)_+ \rVert$, where $H(A)$ is the largest $1/\sigma_{\min}(A_J)$ over the nonempty sets $J$ of independent rows. The number $H(A)$ does not depend on $b$ (@def:lpcx-hoffman, @thm:lpcx-hoffman).
- Let $A x \le b$ be rational with bit size $L$ and $L_0 = L - 2 m (n + 1)$. Each vertex is $\alpha/\beta$ with integers of absolute value below $2^{L_0}$, and if $P \ne \emptyset$, then $P$ has such a point (@def:lpcx-bit-size, @lem:lpcx-vertex-bits). With $\varepsilon = 2^{-2L}$, the system $A x \le b + \varepsilon \mathbf{1}$ has a solution exactly when $A x \le b$ has one, and then its solution set contains a ball of radius $2^{-3L}$ in $B(0, 2^L)$ (@lem:lpcx-relaxation).
- For an ellipsoid $E(z, Q)$ in $\mathbb{R}^n$ with $n \ge 2$ and $c \ne 0$, the ellipsoid $E(z', Q')$ of @eq:lpcx-update contains $\{ x \in E : c^{\mathsf T} x \le c^{\mathsf T} z \}$, and the volume ratio is below $e^{-1/(2(n + 1))}$ (@lem:lpcx-half-ellipsoid). For a rational system with $n \ge 1$ unknowns and bit size $L$, $6 n (n + 1) L$ steps with exact arithmetic decide whether it has a solution. If it has one, then at most $m + 1$ runs on systems of bit size at most $2L$ and Gaussian elimination find a rational solution (@thm:lpcx-khachiyan). For rational data of bit size $L$, the method decides whether $\max \{ c^{\mathsf T} x : A x \le b \}$ is infeasible, unbounded or attained. It finds optimal $x$ and $y$, and the count of its operations and square roots is polynomial in $L$ (@cor:lpcx-optimization). The method with rounding is stated (@thm:lpcx-rounded).
- Let $P$ be a polyhedron with a vertex. If $c^{\mathsf T} x$ is bounded above on $P$, each vertex that is not a maximizer has a better neighbor, so $G(P)$ is connected (@lem:lpcx-connected). $\Delta(d, n)$ is the largest diameter of a polyhedron of dimension $d$ in $\mathbb{R}^d$ with a vertex and at most $n$ facets, and simple polyhedra attain it (@def:lpcx-diameter, @prop:lpcx-simple). For $d \ge 2$, $\Delta(d, n) \le \Delta(d - 1, n - 1)$ if $d < n < 2d$, and $\Delta(d, n) \le \Delta(d - 1, n - 1) + 2 \Delta(d, \lfloor n/2 \rfloor) + 2$ if $d \le \lfloor n/2 \rfloor$ (@lem:lpcx-recursion). For $1 \le d \le n$, $\Delta(d, n) \le (n - d)^{\log_2 d}$, and $\Delta(2, n) = n - 2$ for $n \ge 2$ (@thm:lpcx-diameter).
- A $0/1$-polytope $P$ has $\delta(P) \le \dim P$, and $\delta(P) \le n - d$ if $\dim P = d$ and $P$ has $n$ facets (@prop:lpcx-zero-one).
- A $d$-spindle is a polytope of dimension $d$ in $\mathbb{R}^d$ with two vertices, the apices, such that each facet contains exactly one of them. Its length is the distance of the apices (@def:lpcx-spindle). A $d$-spindle with $n > 2d$ facets and length $l$ gives a $(d + 1)$-spindle with $n + 1$ facets and length at least $l + 1$, by a tilt, a wedge and a cut (@lem:lpcx-cut, @lem:lpcx-wedge, @lem:lpcx-step). So a $d$-spindle with $n$ facets and length $l$ gives a spindle of dimension $n - d$ with $2n - 2d$ facets and length at least $l + n - 2d$ (@thm:lpcx-d-step).
- If a $d$-spindle with $n$ facets has length $l > d$, then a polytope of dimension $n - d$ with $2n - 2d$ facets breaks the Hirsch bound. A $5$-spindle with $48$ facets and length $6$ exists, so a polytope of dimension $43$ with $86$ facets has diameter at least $44$ (@cor:lpcx-hirsch-fails).
- Stated: there is a polynomial algorithm for $\max \{ c^{\mathsf T} x : A x \le b \}$ with rational data whose number of arithmetic operations is bounded by a polynomial in $\operatorname{size}(A)$ (@thm:lpcx-tardos). Let $n > d \ge 3$, and perturb the data with Gaussian noise of relative size $\sigma$. Then the expected number of steps of the two-phase shadow-vertex simplex method is at most a polynomial in $d$, $n$ and $1/\min(\sigma, \sigma_0)$ (@thm:lpcx-smoothed).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I(x)$ | the rows tight at a point $x$; for a set $F$, the rows tight on all of $F$, as $I(F)$ | @sec:lpcx-faces |
| $F_I$ | the face $\{ x \in P : A_I x = b_I \}$ | @sec:lpcx-faces |
| $B$, $N$ | the optimal partition of the variables of a linear program | @sec:lpcx-faces |
| $r_+$ | the vector with the entries $\max(r_i, 0)$ | @sec:lpcx-hoffman |
| $\sigma_{\min}(M)$ | the smallest singular value of a matrix $M$ with independent rows | @sec:lpcx-hoffman |
| $H(A)$ | Hoffman's number of a matrix $A$ | @sec:lpcx-hoffman |
| $\operatorname{size}(r)$ | the bit size of a rational number, vector or matrix $r$ | @sec:lpcx-bits |
| $L$ | the bit size of a system $A x \le b$ | @sec:lpcx-bits |
| $L_0$ | the number $L - 2 m (n + 1)$ for a system $A x \le b$ | @sec:lpcx-bits |
| $E(z, Q)$ | the ellipsoid $\{ x : (x - z)^{\mathsf T} Q^{-1} (x - z) \le 1 \}$ | @sec:lpcx-ellipsoid |
| $S(K, \delta)$ | the points at distance at most $\delta$ from a set $K$ | @sec:lpcx-ellipsoid |
| $G(P)$ | the graph of the vertices and edges of a polyhedron $P$ | @sec:lpcx-diameter |
| $\delta(u, w)$ | the distance of two vertices in the graph of a polyhedron $P$; the diameter of $P$, as $\delta(P)$ | @sec:lpcx-diameter |
| $\Delta(d, n)$ | the largest diameter of a polyhedron of dimension $d$ with a vertex and at most $n$ facets | @sec:lpcx-diameter |
| $s(x)$ | the slack $b_f - a_f^{\mathsf T} x$ of the row $f$ of a wedge | @sec:lpcx-spindles |
| $\pi$ | the projection $(x, t) \mapsto x$ of a wedge to its base | @sec:lpcx-spindles |
