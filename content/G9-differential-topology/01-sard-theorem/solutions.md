---
title: Solutions
---

## Check yourself

::: answer chk:msrd-opening
1. We have $df = 2x(y - 1) \, dx + x^2 \, dy$. This is $0$ exactly for $x = 0$. So the critical points form the line $x = 0$, and the only critical value is $0$.
2. The Cantor function is continuous but not of class $C^1$. At the points of $K$ its difference quotients are not bounded, because on an interval of step $n$ it climbs by $2^{-n}$ over the length $3^{-n}$. So the points of $K$ are not critical points of a $C^1$ function.
3. Yes. A constant function is an example. A function that is constant only on some open set is another one.
:::

::: answer chk:msrd-small-sets
1. Yes. Let $x, y \in A$ and $x \neq y$. Then $|x^2 - y^2| = (x + y)|x - y|$. If $1/j$ is the larger of the two numbers, then $|x - y| \geq \frac1j - \frac{1}{j+1} \geq \frac{1}{2j^2}$. So for $|x - y| < \delta$ we have $x + y \leq 2/j \leq 2\sqrt{2\delta}$. This is at most $\varepsilon$ for small $\delta$.
2. For an arbitrary set the slices can have measure zero while the set does not: the axiom of choice gives such a set, even one with at most one point in each slice. The proof uses @lem:pou-fubini, which needs compact sets: a cover of one compact slice by open boxes also covers all slices near it.
3. About $s$ squares, up to a constant factor. If $|f(x) - f(y)| \leq \varepsilon|x - y|$, then the sum of the lengths of the images is at most a constant times $s \cdot \varepsilon/s = \varepsilon$. So the exponent $1$ is enough.
:::

::: answer chk:msrd-flat
1. The function $xy$ vanishes on $A$, and $d(xy) = y \, dx + x \, dy$ is $0$ only at the origin. Let $f$ be any $C^1$ function that vanishes on $A$. Both partial derivatives are $0$ at the origin. So $A''$ is the origin, and $A'$ is the rest.
2. No point of $K$ is isolated. So $A' = \varnothing$ in both steps of the induction, and the pieces are $K \cap B_i$ with compact intervals $B_i$ and inclusions $\psi_i$. All points of $\mathbb{Z}$ are isolated, so $A_0 = \mathbb{Z}$ and there are no other pieces.
3. In the integration along the segment from $y$ to $x$. The segment must lie in $B_i$, since $\psi_i$ is defined only there.
:::

::: answer chk:msrd-theorem
1. For $\det$ we have $m = 9$ and $n = 1$, so $k = 9$. For $\mathbb{R}^9 \to \mathbb{R}^8$ two derivatives are enough.
2. In the use of @lem:msrd-slices. The image $f(S_r \cap V)$ must be a countable union of compact sets.
3. At the origin $df = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ has rank $1$. At the other critical points the second column is $0$ and the first is not, so the rank is $1$ too.
4. The exponent is $k - 1 = 1$, and $kn - m = 4 - 3 = 1$.
:::

::: answer chk:msrd-sharp
1. For $C$ the intervals have length $\frac14 \cdot \frac13 = \frac1{12}$ and the gaps $\frac14 \cdot \frac1{12} = \frac1{48}$. For $K$ the lengths are $\frac19$ and $\frac1{27}$.
2. We have $1 = 0 + 1$. For $\frac54$ take $1$ and $\frac14$. The number $\frac14 = 2\sum_{j \geq 1} 9^{-j}$ has the digits $0, 2, 0, 2, \dots$ in base three, so it is in $K$.
3. Then $C = K$, all slopes are $1$, and the maximum of the derivative over each gap is $2$. The derivative $G$ is not continuous at the points of $C$. The slopes must go to $0$.
4. No. The point $(x, y)$ is critical exactly when $g'(x) = g'(y) = 0$. This includes all $x, y$ outside $(0, 1)$, where $g$ is constant.
5. Put $P = \frac1t + \frac1{1-t} = \frac{1}{t(1-t)}$. Then $P^2 = w^2 + 4P$, so $P = 2 + \sqrt{w^2 + 4}$. Hence $-w' = \frac1{t^2} + \frac1{(1-t)^2} = P^2 - 2P = w^2 + 4 + 2\sqrt{w^2 + 4}$, and $h' = -w'/\bigl(4\cosh^2(w/2)\bigr)$. Use $2\cosh^2(w/2) = 1 + \cosh w \geq 2 + w^2/2$ and $\sqrt{w^2 + 4} \leq 2 + w^2/4$. They give $h' \leq (8 + \frac32 w^2)/(4 + w^2) \leq 2$. For $t = \frac12$ we have $w = 0$ and $h' = 2$.
:::

::: answer chk:msrd-boundary
1. Let $q_1, q_2, \dots$ be the rational numbers. Let $f$ be smooth with $f(x) = q_j$ near $x = j$, and between these points let it join the constants by step functions. Each rational number is a critical value. The regular values are dense and contain no rational number, so they do not form an open set.
2. For $c \neq \pm 1$. The critical points of $\partial f$ on the circle are $(\pm 1, 0)$, with the values $\pm 1$. For $|c| < 1$ the preimage is a segment with two end points, and for $|c| > 1$ it is empty. For $c = \pm 1$ it is one point of the circle. A point is a manifold without boundary, but $f^{-1}(c) \cap \partial X$ is this point.
3. $M_c = f^{-1}([0, c])$ is the preimage of a compact set (empty for $c < 0$).
:::

::: answer chk:msrd-whitney
1. If $F$ is proper, its image is closed (@thm:sie-proper-embedding). Let the image be closed and $L \subseteq \mathbb{R}^N$ compact. Then $L \cap F(M)$ is compact, and $F$ is a homeomorphism onto $F(M)$. So $F^{-1}(L)$ is compact.
2. For instance $(x, y) \mapsto \bigl( x, y, 1/(1 - x^2 - y^2) \bigr)$, a bowl that rises to infinity over the unit circle.
3. The supports of the functions of one family are disjoint, so near each point the sum is one map. With one family the maps of two neighbouring layers would be added where they overlap, and a sum of two injective immersions need not be an injective immersion.
4. In the exhaustion function. It exists because $M$ has a countable cover by sets with compact closure. The use of @prop:pou-mini-sard also needs countably many charts.
:::

::: answer chk:msrd-computing
1. The point $\frac12$ is the middle of the gap $(\frac14, \frac34)$ of step $0$. With $t = \frac12$ we get $g(\frac12) = \frac13(1 + \frac12) = \frac12$ and $g'(\frac12) = s_0 h'(\frac12) = \frac23 \cdot 2 = \frac43$.
2. Integrate the second derivative along the segment from $p$ to $z$. Since $df_p = 0$, this gives $|df_z| \leq B|z - p| \leq Bh$. For $q$ on the segment we get $|df_q| \leq B|q - p|$ in the same way. A second integration gives $|f(z) - f(p)| \leq \frac12 B|z - p|^2$.
3. A nondegenerate critical point is isolated, so there are only finitely many of them on the torus. Near such a point $p$ we have $|df_z| \geq a|z - p|$, with one $a > 0$ for all of them. Outside these neighbourhoods $|df|$ has a positive minimum, because the torus is compact. So for large $s$ all marked points $z$ lie in the neighbourhoods, and each has a distance of at most $Bh/a$ from a critical point $p$. Then $|f(z) - f(p)| \leq \frac12 B(Bh/a)^2$, and the interval around $f(z)$ has length $Bh^2$. Both are constants times $h^2$, that is, constants times $1/s^2$.
:::

## Exercises

::: solution exr:msrd-cubic
We have $df = (3x^2 - 3) \, dx + 2y \, dy$. The critical points are $(1, 0)$ and $(-1, 0)$, with the values $-2$ and $2$. So $f \leq c$ is a manifold with boundary for all $c \neq \pm 2$ by @prop:msrd-sublevel.
:::

::: solution exr:msrd-constant
Let $\dim N \geq 1$. Then $df_p = 0$ is not onto, so each point of $M$ is critical. There is one critical value. If $\dim N = 0$, then $df_p$ is onto the space $\{0\}$, and there are no critical points. The theorem asks for $k \geq \max(m - n + 1, 1)$, and $f$ is smooth, so it has each class.
:::

::: solution exr:msrd-saddle
The only critical point is the origin, with the value $0$. So all $c \neq 0$ are regular. For $c > 0$ the level is a hyperbola with one branch in $x > 0$ and one in $x < 0$. For $c < 0$ the branches lie in $y > 0$ and in $y < 0$. The level of $0$ consists of the two lines $y = \pm x$. It is not a manifold. A small connected neighbourhood of the origin in it falls into four parts if we remove the origin, and an interval falls into two.
:::

::: solution exr:msrd-determinant
For $\det = x_{11}x_{22} - x_{12}x_{21}$ the partial derivatives are $x_{22}, -x_{21}, -x_{12}, x_{11}$. They are all $0$ only at the matrix $0$. So $0$ is the only critical value, and $\det^{-1}(c)$ is a submanifold of dimension $3$ for each $c \neq 0$. For $c = 0$ only the matrices of rank $1$ form a submanifold of dimension $3$.
:::

::: hint exr:msrd-line
Let $R, \varepsilon > 0$, and let $E_j$ be the set of the points $x \in [-R, R]$ with $|f(y) - f(x)| \leq \varepsilon|y - x|$ whenever $|y - x| < 1/j$. Show that $E_j$ is closed. How long can the image of $E_j$ be?
:::

::: solution exr:msrd-line
Take $R$, $\varepsilon$ and $E_j$ from the hint. The function $f$ is continuous. Let $x_i \in E_j$ with $x_i \to x$, and let $|y - x| < 1/j$. Then $|y - x_i| < 1/j$ for large $i$, and the limit of $|f(y) - f(x_i)| \leq \varepsilon|y - x_i|$ shows $x \in E_j$. So $E_j$ is compact, and so is $f(E_j)$.

Cut $[-R, R]$ into intervals $I$ of length less than $1/j$. For $x, y \in E_j \cap I$ we have $|f(x) - f(y)| \leq \varepsilon|x - y|$. So $f(E_j \cap I)$ lies in an interval of length $\varepsilon|I|$, and $f(E_j)$ has the length at most $2R\varepsilon$.

If $|x| \leq R$ and $f'(x) = 0$, then $x \in E_j$ for some $j$. The sets satisfy $E_1 \subseteq E_2 \subseteq \cdots$. So the values in question lie in the increasing union of the compact sets $f(E_j)$. By the countable additivity of the Lebesgue measure this union has the measure at most $2R\varepsilon$. Here $\varepsilon$ is arbitrary, so the values at the points of $[-R, R]$ have measure zero. Take the union over $R = 1, 2, \dots$
:::

::: solution exr:msrd-square-curve
1. Let $|\gamma'| \leq L$ with $L > 0$. Cut $[0, 1]$ into $s$ equal parts. The image of each part lies in a square of side $2L/s$. The total area is at most $s \cdot 4L^2/s^2 = 4L^2/s$, and this goes to $0$.
2. If two points of $K$ have a distance less than $3^{-2n}$, then their first $2n$ digits agree. Then the first $n$ digits of both coordinates of the images agree, and each coordinate changes by at most $2^{-n}$. So the map is continuous on $K$. It is onto $[0, 1]^2$, since each number in $[0, 1]$ has a binary expansion. On each gap $(a, b)$ of $K$ take the linear map with the given values at $a$ and $b$. Its values lie in the square, which is convex. The extension is continuous at each point of $K$. Near such a point, all values at points of $K$ are near the value there. On a short gap near the point the values lie on the segment between two of them. At an end point of a gap the linear map has the right limit.
:::

::: solution exr:msrd-middle-parts
Consider two intervals of step $n$ with the length $\ell = r^n$ and the first points $a$ and $b$. Their sum is the interval $[a + b, a + b + 2\ell]$. The sums of their parts of step $n + 1$ begin at $a + b$, at $a + b + (1 - r)\ell$ (two times) and at $a + b + 2(1 - r)\ell$. They have the length $2r\ell$.

Let $r \geq \frac13$. Then $2r \geq 1 - r$, so these three intervals cover $[a + b, a + b + 2\ell]$. Let $c \in [0, 2]$. Step by step we find intervals $I_n$ and $J_n$ of step $n$ with $c \in I_n + J_n$, $I_{n+1} \subseteq I_n$ and $J_{n+1} \subseteq J_n$. The common points $x$ of the $I_n$ and $y$ of the $J_n$ lie in $K_r$. We have $|x + y - c| \leq 2r^n$ for all $n$, so $x + y = c$.

Let $r < \frac13$. In each step one interval of sums is replaced by three. So $K_r + K_r$ lies in $3^n$ intervals of length $2r^n$. The total length $2(3r)^n$ goes to $0$.
:::

::: solution exr:msrd-onto
The image has measure zero (@sec:msrd-small-sets). The manifold $N$ is not empty, so it contains a chart domain, whose image is an open set of $\mathbb{R}^n$ and does not have measure zero. So the image is not $N$. The proof covers $M$ by countably many charts, and here it uses that $M$ is second countable. Let $M$ be the set $\mathbb{R}$ with the discrete topology. It satisfies the other conditions for a manifold of dimension $0$. The identity $M \to \mathbb{R}$ is locally constant, so it is smooth, and it is onto.
:::

::: solution exr:msrd-polynomial
The derivative has degree $d - 1$ and is not $0$, so it has at most $d - 1$ roots. For even $d$ the derivative has odd degree and a root, so there is a critical value. For odd $d$ the polynomial $x^d + x$ has the derivative $dx^{d-1} + 1 > 0$ and no critical value. So the answer is: for the even $d$. For degree $4$ take the derivative $12x(x - 1)(x + 2) = 12x^3 + 12x^2 - 24x$. The polynomial $3x^4 + 4x^3 - 12x^2$ has the critical values $0$ at $0$, $-5$ at $1$ and $-32$ at $-2$.
:::

::: solution exr:msrd-shifts
Let $C_j \subseteq \mathbb{R}^n$ be the set of the critical values of $f_j$. It has measure zero, and so has each set $C_j - q$ with $q \in \mathbb{Q}^n$. There are countably many pairs $(j, q)$. So the union of the sets $C_j - q$ has measure zero, and there is a point $a$ outside it. Then $a + q \notin C_j$ for all $j$ and $q$. For one function $f \colon M \to \mathbb{R}$ all levels $a + j$ with $j \in \mathbb{Z}$ are regular. They cut $M$ into the pieces $a + j \leq f \leq a + j + 1$. By @prop:msrd-sublevel for $f$ and $-f$ each piece is a manifold with boundary, since its two levels are disjoint.
:::

::: hint exr:msrd-sum-of-m
In part 1 look at all exponents $i - mn$. In part 2 compare the length of a gap of step $n$ of $K_i$ with $2^{-mn}$, and start with the derivative of the highest order.
:::

::: solution exr:msrd-sum-of-m
1. For $0 \leq i \leq m - 1$ and $n \geq 1$ the number $mn - i$ takes each value $1, 2, 3, \dots$ exactly once. So the elements of $K_0 + \dots + K_{m-1}$ are the sums $\sum_{j \geq 1} \varepsilon_j 2^{-j}$ with $\varepsilon_j \in \{0, 1\}$. By the binary expansion these are the numbers in $[0, 1]$.
2. If $\varepsilon_1, \dots, \varepsilon_n$ are fixed, the other terms have sums between $0$ and $\kappa_n = \sum_{j > n} 2^{i - mj} = 2^{i - mn}/(2^m - 1)$. So $K_i$ is a Cantor set in $[0, \kappa_0]$ with $2^n$ intervals of length $\kappa_n$ in step $n$. The gap of step $n$ lies between the sums with $\varepsilon_{n+1} = 0$ and with $\varepsilon_{n+1} = 1$. It has the length
$$ d_n = 2^{i - m(n+1)} - \kappa_{n+1} = 2^{i - m(n+1)} \, \frac{2^m - 2}{2^m - 1} , \qquad 0 < d_n \leq 2^{-mn} . $$
   Let $b_n = 2^{-n}/((n+1)(n+2))$ be the length of the gaps of step $n$ of $C$, and let $h$ be the step function of @lem:msrd-cantor-function. For $1 \leq j \leq m - 1$ let $G_j$ be $0$ on $C$ and outside $[0, 1]$. On a gap $(a, b)$ of step $n$ let
$$ G_j(x) = d_n b_n^{-j} \, h^{(j)}\Bigl( \frac{x - a}{b_n} \Bigr) . $$
   With $c_j = \max |h^{(j)}|$ we have
$$ |G_j| \leq c_j 2^{-mn} \bigl( 2^n(n+1)(n+2) \bigr)^j \leq c_j 2^{-n} \bigl( (n+1)(n+2) \bigr)^{m-1} $$
   on this gap, and this goes to $0$ as $n \to \infty$. The derivatives of $h$ go to $0$ at the ends $0$ and $1$. So $G_j$ is continuous, by the argument in the proof of @lem:msrd-cantor-function.

   Let $g_i(x) = \int_0^x G_1$. Then $g_i$ is of class $C^1$ with $g_i' = G_1$. For $1 \leq j \leq m - 2$ we have $G_j(x) = \int_0^x G_{j+1}$. In each gap $G_{j+1}$ is the derivative of $G_j$, and its integral over a whole gap is $0$, since $G_j$ goes to $0$ at both ends. As $C$ has measure zero, only the gap that contains $x$ gives a contribution, and this is $G_j(x)$. So $G_j$ is of class $C^1$ with the derivative $G_{j+1}$. Hence $g_i$ is of class $C^{m-1}$, and its derivatives of the orders $1, \dots, m - 1$ are $0$ on $C$. The integral of $G_1 \geq 0$ over a gap of step $n$ is $d_n$. The intervals of step $n$ of $K_i$ have the total length $2^n\kappa_n \to 0$. So, as in the proof of the lemma, $g_i$ sends each point of $C$ to the point of $K_i$ with the same address, and $g_i(C) = K_i$.
3. Let $f(x) = g_0(x_1) + g_1(x_2) + \dots + g_{m-1}(x_m)$. It is of class $C^{m-1}$. All its partial derivatives of order $1$ are $0$ on $C^m = C \times \dots \times C$, and $f(C^m) = K_0 + \dots + K_{m-1} = [0, 1]$.
:::

::: hint exr:msrd-planes
A plane with the unit normal vector $a$ is tangent to $S$ at $p$ exactly when $a$ is normal to $S$ at $p$ and $c = p \cdot a$. How many such pairs are there?
:::

::: solution exr:msrd-planes
1. Let $f_a \colon S \to \mathbb{R}$, $f_a(p) = p \cdot a$. By Sard's theorem almost every $c$ is a regular value. Then $f_a^{-1}(c)$ is empty or a smooth curve (@thm:sie-regular-level-set), and it is the intersection of $S$ with the plane.
2. The plane of $(a, c)$ is tangent to $S$ at $p$ exactly when $p \cdot a = c$ and $a \perp T_pS$. Cover $S$ by countably many open sets $V_i$, each with a smooth unit normal field $\nu_i$. Then the pairs in question are the points of the images of the maps
$$ V_i \to S^2 \times \mathbb{R} , \qquad p \mapsto \bigl( \pm\nu_i(p), \, \pm p \cdot \nu_i(p) \bigr) . $$
   They are countably many smooth maps from surfaces to a manifold of dimension $3$. By @prop:pou-mini-sard the images have measure zero.
:::

::: solution exr:msrd-one-more
1. If $M = \varnothing$, there is nothing to show. Let $\rho$ be a smooth exhaustion function (@prop:pou-exhaustion). The map $(F, \rho) \colon M \to \mathbb{R}^{N+1}$ is injective, and its derivative is injective, because $F$ has these properties. The preimage of a compact set is a closed subset of some compact set $\rho \leq R$, so it is compact. A proper injective immersion is an embedding with a closed image (@thm:sie-proper-embedding).
2. The inclusion is an embedding. Suppose that $F \colon \mathbb{R}^2 \setminus \{0\} \to \mathbb{R}^2$ is an embedding with a closed image. The dimensions agree, so $F$ is a local diffeomorphism, and the image is open. It is also closed and not empty, so it is $\mathbb{R}^2$. Then $\mathbb{R}^2 \setminus \{0\}$ is homeomorphic to $\mathbb{R}^2$. This is false, since only one of them is simply connected.
:::

::: hint exr:msrd-dense-embeddings
Start with $(f, e) \colon M \to \mathbb{R}^{N+q}$, where $e \colon M \to \mathbb{R}^q$ is an embedding, and remove the last coordinates one after the other. For one step let $(g, s) \colon M \to \mathbb{R}^{N'} \times \mathbb{R}$ be an injective immersion with $N' \geq 2n + 1$. For which $a \in \mathbb{R}^{N'}$ is $g + sa$ not an injective immersion?
:::

::: solution exr:msrd-dense-embeddings
Let $(g, s) \colon M \to \mathbb{R}^{N'} \times \mathbb{R}$ be an injective immersion with $N' \geq 2n + 1$. We show that $g + sa$ is an injective immersion for almost all $a \in \mathbb{R}^{N'}$.

*Injective.* Let $g(p) + s(p)a = g(q) + s(q)a$ with $p \neq q$. If $s(p) = s(q)$, then $g(p) = g(q)$, and this is impossible. So $a = -(g(p) - g(q))/(s(p) - s(q))$. These vectors form the image of a smooth map on the open set $s(p) \neq s(q)$ of $M \times M$, which has dimension $2n < N'$. The image has measure zero.

*Immersion.* Let $dg(v) + ds(v)a = 0$ with $v \neq 0$. If $ds(v) = 0$, then $dg(v) = 0$, and this is impossible. So we may scale $v$ to $ds(v) = 1$, and then $a = -dg(v)$. The function $ds$ on $TM$ has the regular value $1$, because its derivative along the ray through $v$ is $1$ there. So the vectors with $ds(v) = 1$ form a manifold of dimension $2n - 1 < N'$ (for $n = 0$ there are none). Its image under $v \mapsto -dg(v)$ has measure zero.

Now start with $(f, e) \colon M \to \mathbb{R}^{N+q}$. It is an injective immersion, because $e$ is one (@prop:pou-compact-embedding). We remove the last coordinate $q$ times. At each time the new target has a dimension of at least $N \geq 2n + 1$, so there is a good $a$ as small as we like. The functions are bounded on the compact manifold $M$. So in each step the first $N$ coordinates change by a vector of length less than $\varepsilon/q$. At the end we have an injective immersion $F \colon M \to \mathbb{R}^N$ with $|F - f| < \varepsilon$. As $M$ is compact, $F$ is proper, and so it is an embedding (@thm:sie-proper-embedding).
:::

::: solution exr:msrd-connected
1. The function $f$ is continuous, so $f(A)$ is connected, that is, an interval, a point or empty. By @thm:msrd-morse-sard with $n = 1$ and $k = m$ it has measure zero. So it contains at most one point.
2. Let $\gamma \colon [0, 1] \to U$ be a continuous curve with the image $A$ and the length $L$. There is an $r > 0$ such that the set $B$ of the points at a distance of at most $r$ from $A$ is a compact subset of $U$. On $B$ the derivative $df$ is uniformly continuous. Let $\varepsilon > 0$, and let $0 < \delta < r$ be such that $|df_z| \leq \varepsilon$ if $z$ has a distance less than $\delta$ from a point of $A$. For $x, y \in A$ with $|x - y| < \delta$ the segment from $x$ to $y$ lies in this region, so $|f(x) - f(y)| \leq \varepsilon|x - y|$. Take $0 \leq t < t' \leq 1$ and points $t = t_0 < \dots < t_l = t'$ with $|\gamma(t_j) - \gamma(t_{j-1})| < \delta$. Then
$$ |f(\gamma(t')) - f(\gamma(t))| \leq \varepsilon \sum_{j=1}^{l} |\gamma(t_j) - \gamma(t_{j-1})| \leq \varepsilon L . $$
   Here $\varepsilon$ is arbitrary, so $f$ is constant on $A$.
:::

::: hint exr:msrd-hoelder
Repeat the proof of @lem:msrd-flat. Show that the functions of class $C^{k,\beta}$ that vanish on $A$ satisfy $|f(\psi_i(x))| \leq c|x - y|^{k+\beta}$ on the pieces. Which class has the function $h$ of the implicit function theorem?
:::

::: solution exr:msrd-hoelder
For $k = 0$ let $C^{0,\beta}$ be the functions that satisfy a Hölder condition with the exponent $\beta$ near each point. On a compact set $L$ such a function satisfies $|f(x) - f(y)| \leq c|x - y|^\beta$ with one constant. For near points this follows from a finite cover, and for the other points from the bound of $f$ on $L$.

*A form of the lemma.* Claim: for all $m, k \geq 0$ and each $A \subseteq U \subseteq \mathbb{R}^m$ there are pieces $A_i$ and embeddings $\psi_i$ as in @lem:msrd-flat with the following property. Each $f$ of class $C^{k,\beta}$ on $U$ with $f = 0$ on $A$ has constants $c_i$ with
$$ |f(\psi_i(x))| \leq c_i|x - y|^{k+\beta} \qquad \text{for all } x, y \in B_i \text{ with } \psi_i(y) \in A_i . $$
We go through the proof of @lem:msrd-flat with this class $\mathcal{F}$ of functions. The case $m = 0$ is the same. For $k = 0$ the claim is the Hölder condition on $B_i$. In the step the points of $A''$ need no change: the partial derivatives are of class $C^{k-1,\beta}$ and vanish on $A''$, so they are at most $c|z - y|^{k-1+\beta}$ along $\psi_i$. The integral over the segment gives $c'|x - y|^{k+\beta}$.

For the points of $A'$ we need that $f \circ \varphi$ is of class $C^{k,\beta}$, where $\varphi(w) = (w, h(w))$. The sum and the product of functions of class $C^{j,\beta}$ are of this class, and so is $1/u$ for $u \neq 0$. If $u$ is of class $C^{0,\beta}$ and $\varphi$ is of class $C^1$, then $u \circ \varphi$ is of class $C^{0,\beta}$. By the chain rule and induction on $j$, the function $u \circ \varphi$ is of class $C^{j,\beta}$ if $u$ and $\varphi$ are, for $j \geq 1$. For the function $h$ we have
$$ \partial_i h(w) = -\frac{\partial_i g(w, h(w))}{\partial_m g(w, h(w))} , \qquad 1 \leq i \leq m - 1 . $$
The partial derivatives of $g$ are of class $C^{k-1,\beta}$, and $h$ is of class $C^1$. If $h$ is of class $C^{j,\beta}$ for some $1 \leq j \leq k - 1$, or if $j = 0$, then the right side is of class $C^{j,\beta}$. So $h$ is of class $C^{j+1,\beta}$. After $k$ steps $h$ is of class $C^{k,\beta}$. This proves the claim.

*The values.* Now let $f$ and $A$ be as in the exercise. The functions $\partial_j f$ are of class $C^{k-1,\beta}$ and vanish on $A$. We apply the claim with $k - 1$. The countable set $A_0$ has a countable image. Let $A_i$ be another piece with $\psi = \psi_i$ and $B = B_i$. Integration as in @eq:msrd-rank-zero gives
$$ |f(\psi(x)) - f(\psi(y))| \leq c|x - y|^{k+\beta} \qquad \text{for } x, y \in B , \ \psi(x), \psi(y) \in A_i . $$
There is a $\mu > 0$ with $|\psi(x) - \psi(y)| \geq \mu|x - y|$ for all $x, y \in B$. If not, there are $x_l \neq y_l$ in $B$ with $|\psi(x_l) - \psi(y_l)|/|x_l - y_l| \to 0$. After passing to subsequences $x_l \to x$ and $y_l \to y$. Then $\psi(x) = \psi(y)$, so $x = y$. But by the inverse function theorem for a map that extends $\psi$, the quotient has a positive lower bound near $(x, x)$. This is a contradiction. So
$$ |f(p) - f(q)| \leq c\mu^{-k-\beta}|p - q|^{k+\beta} \qquad \text{for all } p, q \in A_i . $$
Let $\varepsilon > 0$ and let $D_j$ be the sets of the hypothesis. Then $f(A_i \cap D_j)$ lies in an interval of length $c\mu^{-k-\beta}(\operatorname{diam} D_j)^{k+\beta}$. If the diameter is $0$, it is a point. The sum of these lengths is less than $c\mu^{-k-\beta}\varepsilon$. So $f(A_i)$ has measure zero, and so has $f(A)$.

The paper of Norton treats this case and others with the same induction [@norton1986].
:::

::: solution exr:msrd-random
The program `examples/G9/sard` started Newton's method from $24 \times 24$ points for each function.

1. The functions had between $10$ and $34$ critical points, and $21.8$ on average. The most frequent number was $20$. For each function the sum in step 3 of @alg:msrd-critical-values was $0$.
2. The smallest difference was about $5.5 \cdot 10^{-5}$. So all critical values of each function were different. With other random numbers you get other counts of the same kind.
3. The number of the extreme points minus the number of the saddle points is $0$. So both numbers are equal, and the sum of two equal integers is even.
:::

::: solution exr:msrd-lean
The lemma asks for a derivative within $s$ at each point and for its determinant. The derivative is the linear map $t \mapsto t \cdot 0$ of $\mathbb{R}$, and its determinant is $0$.

```lean
open MeasureTheory in
example {f : ℝ → ℝ} {s : Set ℝ} (h : ∀ x ∈ s, HasDerivWithinAt f 0 s x) :
    volume (f '' s) = 0 := by
  refine addHaar_image_eq_zero_of_det_fderivWithin_eq_zero volume
    (fun x hx => (h x hx).hasFDerivWithinAt) fun x _ => ?_
  simp
```

The statement does not ask for a continuous derivative, so it also solves @exr:msrd-line.
:::
