---
title: Solutions
---

::: solution exr:alfe-square-disc
By @thm:mixv-steiner with $n = 2$, $\operatorname{area}(sK + tB) = s^2 + 4st + \pi t^2$, since the perimeter of $K$ is $4$. So $V(K, B) = 2$, and @thm:alfe-main says $4 \ge 1 \cdot \pi$. The polynomial $1 + 4t + \pi t^2$ has the discriminant $16 - 4\pi > 0$, so it has two real roots, $t = (-2 \pm \sqrt{4 - \pi})/\pi$, that is, about $-0.3417$ and $-0.9316$.
:::

::: solution exr:alfe-six-forms
We use condition 5 of @lem:alfe-hyperbolic and @def:alfe-one-positive.

1. $x_1^2 - x_2^2$: the eigenvalues are $1$ and $-1$. Yes.
2. $x_1^2 + x_2^2 - x_3^2$: it is positive definite on the plane of $e_1$ and $e_2$. No.
3. $x_1 x_2 + x_2 x_3 + x_3 x_1$: the matrix is $\frac12 (J - I)$, where $J$ has all entries $1$. Its eigenvalues are $1$, for $(1, 1, 1)$, and $-\frac12$ twice. Yes.
4. $x_1^2$ on $\mathbb{R}^2$: the eigenvalues are $1$ and $0$. Yes.
5. $-x_1^2 - x_2^2$: no vector $w$ has $Q(w, w) > 0$. No.
6. $x_1 x_2 - x_3^2$: the eigenvalues are $\frac12$, $-\frac12$ and $-1$. Yes.
:::

::: solution exr:alfe-small-poset
The elements $0$ and $1$ are the only minimal elements. After $0$ the next element must be $1$, and then $2, 3$ or $3, 2$ follow. After $1$ come $0, 2, 3$ or $0, 3, 2$ or $3, 0, 2$. So the extensions are $0123$, $0132$, $1023$, $1032$ and $1302$. The element $1$ is in place $2$ twice and in place $1$ three times, so $N = (3, 2, 0, 0)$. Then $N_2^2 = 4 \ge N_1 N_3 = 0$ and $N_3^2 = 0 \ge N_2 N_4 = 0$, and there are no internal zeros. This agrees with @exr:alfe-zeros, with $a = 0$ and $b = 2$.
:::

::: solution exr:alfe-diagonal
Let $A = \operatorname{diag}(1, 4)$ and $C = \operatorname{diag}(4, 1)$. Then $2D(A, C) = \det(\operatorname{diag}(5, 5)) - 4 - 4 = 17$, so $D(A, C) = 17/2$. With @eq:alfe-per, $2D(A, C)$ is the permanent of the matrix with the rows $(1, 4)$ and $(4, 1)$, which is $1 + 16 = 17$. The theorem says $(17/2)^2 = 72.25 \ge \det A \det C = 16$.
:::

::: solution exr:alfe-pascal
Let $k < m < N$. Since $a_m/a_{m-1} = m/(m - k)$ and $a_{m+1}/a_m = (m + 1)/(m + 1 - k)$,
$$ \frac{a_m^2}{a_{m-1} a_{m+1}} = \frac{m (m + 1 - k)}{(m - k)(m + 1)} . $$
The numerator minus the denominator is $k > 0$, so $a_m^2 > a_{m-1} a_{m+1}$. The second sequence is not log-concave, since $2^2 = 4 < 1 \cdot 6$.
:::

::: solution exr:alfe-hexagon
For the regular hexagon all angles are $\pi/3$, and each normal has two neighbours. By @eq:alfe-polygon-matrix, $M = \frac{2}{\sqrt 3} (C - I)$, where $C$ is the matrix of the cycle of length $6$, with the eigenvalues $2\cos(2\pi k/6)$, that is, $2, 1, 1, -1, -1, -2$. For $h = \mathbf 1$ each edge has the length $2/\sqrt 3$, so $A = \frac{\sqrt 3}{2} M = C - I$ has the eigenvalues $1, 0, 0, -2, -2, -3$. For $h = (2, 3, 2, 3, 2, 3)$ the edges have the lengths $\frac{2}{\sqrt3}(h_{i-1} + h_{i+1} - h_i)$, that is, $8/\sqrt 3$ and $2/\sqrt 3$. So $p_i = 4/\sqrt 3$ for $h_i = 2$ and $p_i = 2/(3\sqrt 3)$ for $h_i = 3$. Then $Ax = \lambda x$ reads $\frac12 (x_{i-1} + x_{i+1} - x_i) = \lambda x_i$ at the places with $h_i = 2$ and $3(x_{i-1} + x_{i+1} - x_i) = \lambda x_i$ at the others. Try $x_j = u e^{\mathrm{i} j \varphi}$ at the first places and $x_j = v e^{\mathrm{i} j \varphi}$ at the others, with $\varphi \in \{0, \pi/3, 2\pi/3\}$. This gives the $2 \times 2$ matrix with the rows $(-\frac12, \cos\varphi)$ and $(6\cos\varphi, -3)$, so $\lambda^2 + 3.5 \lambda + 1.5 - 6\cos^2\varphi = 0$. For $\varphi = 0$ the roots are $1$ and $-4.5$. For $\varphi = \pi/3$ and $2\pi/3$ they are $0$ and $-3.5$. So the eigenvalues are $1, 0, 0, -3.5, -3.5, -4.5$, as the program finds. In both cases $1$ is simple and no eigenvalue lies in $(0, 1)$.
:::

::: solution exr:alfe-three-bodies
By @thm:alfe-main with $C_3 = M$, $V(K, L, M)^2 \ge V(K, K, M) \, V(L, L, M)$. By @thm:mixv-first, $V(K, K, M)^3 \ge \operatorname{vol}(K)^2 \operatorname{vol}(M)$ and $V(L, L, M)^3 \ge \operatorname{vol}(L)^2 \operatorname{vol}(M)$. All numbers are $\ge 0$, so $V(K, L, M)^6 \ge \operatorname{vol}(K)^2 \operatorname{vol}(L)^2 \operatorname{vol}(M)^2$. Take the square root.
:::

::: solution exr:alfe-product
$(a_j b_j)^2 = a_j^2 b_j^2 \ge a_{j-1} a_{j+1} b_{j-1} b_{j+1}$, since all numbers are $\ge 0$. The sum is not log-concave in general: $(4, 2, 1)$ and $(1, 2, 4)$ are log-concave, but $(5, 4, 5)$ is not, since $16 < 25$.
:::

::: solution exr:alfe-lean-reversed
The difference of the two sides is $(x_1 y_2 - x_2 y_1)^2$. So `nlinarith` with this square proves it:

```lean
theorem g26_alfe_reversed (x₁ x₂ y₁ y₂ : ℝ) :
    (x₁ ^ 2 - x₂ ^ 2) * (y₁ ^ 2 - y₂ ^ 2) ≤ (x₁ * y₁ - x₂ * y₂) ^ 2 := by
  nlinarith [sq_nonneg (x₁ * y₂ - x₂ * y₁)]
```

The form $Q(x, y) = x_1 y_1 - x_2 y_2$ has one positive direction, and the claim is $Q(x, y)^2 \ge Q(x, x) Q(y, y)$. In the plane, $Q(x, y)^2 - Q(x, x) Q(y, y) = -\det(M) \det[x \,|\, y]^2$ for each form with the matrix $M$, by @eq:alfe-gram with $x = e_1$ and $y = e_2$. Here $\det M = -1$, so the difference is $\ge 0$ for all $x$ and $y$. In $\mathbb{R}^3$ the condition $Q(y, y) \ge 0$ is needed, as the third question in the check of @sec:alfe-opening shows.
:::

::: solution exr:alfe-newton
Let $K$ be the box with the sides $a_1, \dots, a_n$, and $C = [0, 1]^n$. In @prop:mixv-boxes take $j$ rows equal to $(a_1, \dots, a_n)$ and $n - j$ rows equal to $(1, \dots, 1)$. A permutation gives the product $\prod_{c \in S} a_c$, where $S$ is the set of columns of the first $j$ rows, and each set $S$ of size $j$ comes from $j! \, (n - j)!$ permutations. So $V(K[j], C[n - j]) = j! \, (n - j)! \, e_j / n! = e_j / \binom{n}{j}$. By @cor:alfe-log-concave with $m = n$, these numbers form a log-concave sequence in $j$.
:::

::: solution exr:alfe-cylinder
The set $Z + tB$ is the union of $Z$, two discs of radius $r$ and thickness $t$, a tube of volume $\pi((r + t)^2 - r^2) h$, and a solid of revolution over the two circles of the edges. The cross-section of that solid is two quarter discs of radius $t$, with centroids at the distance $r + 4t/(3\pi)$ from the axis. By the rule of Pappus its volume is $2 \cdot \frac{\pi t^2}{4} \cdot 2\pi (r + \frac{4t}{3\pi}) = \pi^2 r t^2 + \frac{4\pi}{3} t^3$. The sum is the claimed polynomial. So $W_0 = \pi r^2 h$, $W_1 = \frac{2\pi}{3} r (r + h)$ and $W_2 = \frac{\pi}{3} (h + \pi r)$. Then $W_1^2 \ge W_0 W_2$ reads $\frac49 (r + h)^2 \ge \frac13 h (h + \pi r)$, that is, $4r^2 + (8 - 3\pi) rh + h^2 \ge 0$. Since $|8 - 3\pi| < 1.5 < 4$, this quadratic form in $r$ and $h$ has a negative discriminant, so it is positive.
:::

::: solution exr:alfe-interlacing
By @thm:spectral-real there are an orthonormal basis $v_1, \dots, v_n$ of $\mathbb{R}^n$ with $Q(v_j, v_k) = 0$ for $j \ne k$ and $Q(v_j, v_j) = \lambda_j$, and an orthonormal basis $w_1, \dots, w_{n-1}$ of $U$ with $Q(w_j, w_k) = 0$ for $j \ne k$ and $Q(w_j, w_j) = \mu_j$.

The span of $w_1, \dots, w_i$ has dimension $i$, and the span of $v_i, \dots, v_n$ has dimension $n + 1 - i$. The sum is $n + 1$, so the two spaces share a unit vector $x$. On the first space $Q(x, x) \ge \mu_i$, since $Q(x, x)$ is an average of $\mu_1, \dots, \mu_i$ with the squares of the coordinates as weights. On the second $Q(x, x) \le \lambda_i$ in the same way. So $\mu_i \le \lambda_i$. The span of $w_i, \dots, w_{n-1}$ has dimension $n - i$, and the span of $v_1, \dots, v_{i+1}$ has dimension $i + 1$. A common unit vector $x$ gives $\lambda_{i+1} \le Q(x, x) \le \mu_i$.

Now let $Q(w, w) > 0$, and let $Q(x, x) \le 0$ whenever $Q(x, w) = 0$. The linear map $x \mapsto Q(x, w)$ is not $0$, so its kernel $U$ has dimension $n - 1$. Since $Q \le 0$ on $U$, $\mu_1 \le 0$, and so $\lambda_2 \le \mu_1 \le 0$. Since $Q(w, w) > 0$, $\lambda_1 > 0$. So exactly one eigenvalue is positive.
:::

::: solution exr:alfe-zeros
If $\sigma(z) = i$, the $a$ elements below $z$ come before it and the $b$ elements above it come after it, so $a + 1 \le i \le n - b$. Conversely, let $D$ and $U$ be the sets below and above $z$, and let $R$ be the rest. Take a linear extension of the subposet $R$, and let $R_1$ be its first $i - 1 - a$ elements. If $w < r$ with $r \in R_1$, then $w \notin U \cup \{z\}$, since otherwise $r \in U$. So $w \in D$ or $w \in R_1$. Thus $D \cup R_1$ is closed downward. List $D \cup R_1$ by a linear extension, then $z$, then the rest by a linear extension. Each block is closed downward in what remains, so this is a linear extension with $\sigma(z) = i$.
:::

::: solution exr:alfe-several
Use induction on $m$. For $m = 1$ there is equality. Let $m \ge 2$. The claim for $m - 1$, with the list $(K_m, C)$ in place of $C$, gives
$$ V(K_1, \dots, K_m, C)^{m-1} \ge \prod_{i < m} V(K_i[m - 1], K_m, C) . $$
By @cor:alfe-log-concave for $K_i$ and $K_m$, with $a_j = V(K_i[m - j], K_m[j], C)$, and @eq:alfe-long with $(i, j, k) = (0, 1, m)$, we get $V(K_i[m - 1], K_m, C)^m \ge V(K_i[m], C)^{m-1} V(K_m[m], C)$. So the right side above is at least $\prod_{i < m} V(K_i[m], C)^{(m-1)/m} \cdot V(K_m[m], C)^{(m-1)/m}$. Raise both sides to the power $m/(m - 1)$.
:::

::: solution exr:alfe-plane-equality
*Step 1.* Let $M$ be a convex body and $s \ge 0$. By @eq:alfe-plane for $K + sM$ and $L$,
$$ f(s) = \big( V(K, L) + s V(M, L) \big)^2 - \big( \operatorname{vol}(K) + 2s V(K, M) + s^2 \operatorname{vol}(M) \big) \operatorname{vol}(L) \ge 0 . $$
Also $f(0) = 0$, so $f'(0) \ge 0$. This says $V(K, L) V(M, L) \ge V(K, M) \operatorname{vol}(L)$, that is, $V(K, M) \le a V(L, M)$. With $K$ and $L$ exchanged we get $V(L, M) \le b V(K, M)$ with $b = V(K, L)/\operatorname{vol}(K)$. Since $K$ and $L$ have interior points, $V(K, L) > 0$ by @prop:mixv-positive, so $a > 0$ and $b > 0$. Here $ab = 1$, so $a V(L, M) \le ab V(K, M) = V(K, M)$, and the two sides are equal.

*Step 2.* Let $g = h_K - a h_L$ on $\mathbb{R}^2$. This function is continuous, and $g(tv) = t g(v)$ for $t \ge 0$. We show that
$$ g(v_1) + g(v_2) + g(v_3) = 0 \quad \text{if } v_1 + v_2 + v_3 = 0 \text{ and } v_1, v_2 \text{ are independent.} $$
Since $v_1$ and $v_2$ are independent, any two of the three vectors are independent. Turn the three vectors counterclockwise by $90^\circ$ and put them end to end, in the order $v_1, v_2, v_3$ if $\det[v_1 \,|\, v_2] > 0$ and in the order $v_1, v_3, v_2$ if not. They are the edges of a triangle $M$, and since $\det[v_1 \,|\, v_3] = -\det[v_1 \,|\, v_2]$, we go around $M$ counterclockwise. Then $v_j = l_j u_j$, where $l_j$ is the length of an edge and $u_j$ its outer unit normal. By @eq:mixv-area-measure and @eq:mixv-polytope-measure with $n = 2$, $2V(M, K) = \sum_j l_j h_K(u_j) = \sum_j h_K(v_j)$, and the same holds for $L$. So the sum is $2V(K, M) - 2a V(L, M) = 0$.

*Step 3.* A translation of $K$ by $x$ adds the linear function $v \mapsto \langle x, v \rangle$ to $g$, and Step 2 stays true. So we may assume that $g(e_1) = g(e_2) = 0$. For $s, t > 0$ take $v_1 = s e_1$ and $v_2 = t e_2$ in Step 2. This gives $g(-s, -t) = 0$. By continuity $g(-e_1) = g(-e_2) = 0$. Now the pairs $-s e_1, -t e_2$ and $s e_1, -t e_2$ and $-s e_1, t e_2$ give $g = 0$ in the other three open quadrants. So $g = 0$, that is, $h_K = h_{aL}$, and $K = aL$ by part 4 of @prop:cbod-support-rules. Before the translation this reads $K = aL - x$, a translate of $aL$.
:::

::: solution exr:alfe-waerden
For $k = 2$ the row and column sums force the matrix to have the rows $(a, 1 - a)$ and $(1 - a, a)$ with $0 \le a \le 1$. Its permanent is $a^2 + (1 - a)^2 = \frac12 + 2 (a - \frac12)^2 \ge \frac12 = 2!/2^2$, with equality only for $a = \frac12$.

Let $k = 3$. Each place $(i, j)$ lies on exactly one even permutation and on exactly one odd permutation. Let $S_1, S_2, S_3$ be the sums of the entries on the three even permutations, and $T_1, T_2, T_3$ those on the odd ones. Put $x_p = (S_p - 1)/3$ and $y_q = (T_q - 1)/3$. All entries together have the sum $3$, so $\sum_p x_p = \sum_q y_q = 0$. Let $(i, j)$ lie on the $p$-th even and the $q$-th odd permutation. Two different permutations of three elements that agree in two places agree in all three, so these two permutations have only the place $(i, j)$ in common. So the other two places of each of them are the four places outside row $i$ and column $j$, and the entries there have the sum $3 - 1 - 1 + a_{ij}$. So $S_p + T_q = 2a_{ij} + 1 + a_{ij}$, that is, $a_{ij} = \frac13 + x_p + y_q$.

The $p$-th even permutation meets each odd one in one place. So its product is $\prod_q (c + y_q) = c^3 - \frac12 c \lVert y \rVert^2 + y_1 y_2 y_3$ with $c = \frac13 + x_p$, since $\sum_q y_q = 0$ gives $y_1 y_2 + y_2 y_3 + y_3 y_1 = -\frac12 \lVert y \rVert^2$. With $\sum_p x_p^3 = 3 x_1 x_2 x_3$ the sum over $p$ is $\frac19 + \lVert x \rVert^2 + 3 x_1 x_2 x_3 - \frac12 \lVert y \rVert^2 + 3 y_1 y_2 y_3$. Add the same for the odd permutations:
$$ \operatorname{per}(A) = \tfrac29 + \big( \tfrac12 \lVert x \rVert^2 + 6 x_1 x_2 x_3 \big) + \big( \tfrac12 \lVert y \rVert^2 + 6 y_1 y_2 y_3 \big) . $$
Let $x_1 = -\alpha$ be the least of the $x_p$, so $\alpha \ge 0$ and $x_2 + x_3 = \alpha$. Then $x_2 x_3 \le \alpha^2/4$, and the first bracket is $\alpha^2 - (1 + 6\alpha) x_2 x_3 \ge \frac34 \alpha^2 (1 - 2\alpha)$. In the same way the second bracket is at least $\frac34 \beta^2 (1 - 2\beta)$, where $-\beta$ is the least of the $y_q$. The entry $\frac13 - \alpha - \beta$ of $A$ is not negative, so $\alpha, \beta \le \frac13$. So $\operatorname{per}(A) \ge \frac29 = 3!/3^3$. Equality gives $\alpha = \beta = 0$. Then all $x_p$ and $y_q$ are $\ge 0$ with the sum $0$, so they are $0$, and all entries are $\frac13$.
:::

::: solution exr:alfe-h-vector
Here $h_0 = 1$, $h_i = h_{d-i}$, $g_1 = h_1 - 1 \ge 0$, and for $d \ge 4$, $g_2 = h_2 - h_1$ with $0 \le g_2 \le g_1 (g_1 + 1)/2$. For $d \le 3$ the vector is $(1, h_1, 1)$ or $(1, h_1, h_1, 1)$ with $h_1 \ge 1$, and the claim is $h_1^2 \ge 1$ or $h_1^2 \ge h_1$. For $d = 4$ and $d = 5$ the inner entries are $h_1, h_2$ and their mirror images. First $h_2 \le h_1 + (h_1 - 1) h_1 / 2 = h_1 (h_1 + 1)/2 \le h_1^2$, which is $h_1^2 \ge h_0 h_2$. Next $h_2 \ge h_1$, so $h_2^2 \ge h_1 h_3$, where $h_3 = h_1$ for $d = 4$ and $h_3 = h_2$ for $d = 5$. For $(1, 3, 3, 1)$: $9 \ge 3$. For $(1, 4, 10, 4, 1)$: $16 \ge 10$ and $100 \ge 16$. Here $g = (1, 3, 6)$ and $6 \le 3 \cdot 4/2$; it is the h-vector of the cyclic polytope of dimension $4$ with $8$ vertices.
:::

::: solution exr:alfe-ball-equality
This is a case of [@shenfeldvanhandel2023, Theorem 14.6], with $m = 1$ and $M = B$, where all other bodies are copies of $B$. Since $K$ and $L$ have interior points, $V(K, L, B[n - 2]) > 0$ by @prop:mixv-positive. The theorem says that equality holds if and only if $K$ and $aL + v$ have the same supporting hyperplanes in all $(n - 2)$-extreme normal directions of $B$, for some $a > 0$ and $v$ [@shenfeldvanhandel2023, Definition 14.4]. Each boundary point of $B$ has only one unit normal, so no point has $n \ge 3$ linearly independent normals, and each direction is $(n - 2)$-extreme. So $h_K = h_{aL + v}$ everywhere, and $K = aL + v$ by part 4 of @prop:cbod-support-rules.
:::

::: answer chk:alfe-opening

1. $V(K, L) = (1 \cdot 1 + 1 \cdot 3)/2 = 2$, and $\operatorname{vol}(K + tL) = (1 + 3t)(1 + t)$ has the roots $-\frac13$ and $-1$.
2. With $a = b = 1$ the equality $(c + d)^2/4 = cd$ means $(c - d)^2 = 0$. So $L$ must be a square.
3. $x = e_2$ and $y = e_3$: $q(x, y)^2 = 0 < 1 = q(x, x) q(y, y)$.
:::

::: answer chk:alfe-forms

1. No. It is positive definite on the plane of $e_1$ and $e_4$.
2. $q(x, y)^2 - q(x, x) q(y, y) = 0 + 1 = 1$. Also $q(u, v) = 2$ and $q(u, u) = q(v, v) = 0$, so the left side of @eq:alfe-gram is $4$. Here $ad - bc = -1 - 1 = -2$, and $(-2)^2 \cdot 1 = 4$.
3. The entries off the diagonal are negative. The positive vector $(1, 1)$ is an eigenvector for $-1$, and the largest eigenvalue is $1$, with the eigenvector $(1, -1)$.
:::

::: answer chk:alfe-fan

1. $H$ is the set of $h$ with $h_1 + h_3 > 0$ and $h_2 + h_4 > 0$. For example, $(1, 0, 0, 0) = (2, 1, 0, 0) - (1, 1, 0, 0)$.
2. The neighbours are the facets with the normals $e_2, -e_2, e_3, -e_3$. All angles are $\pi/2$, so $(L_1 h)_j = h_j$, and $L_1 h = (2, 0, 2, 0)$. These are the facet numbers of the square $[0, 2]^2$ in $e_1^\perp$.
3. Each vertex lies in exactly two edges, so the triangle is simple, and it has interior points. Any two edges meet in a vertex, a face of dimension $0 = n - 2$. So each edge has the other two as neighbours.
:::

::: answer chk:alfe-proof

1. The case $n = 2$ uses @eq:alfe-plane, which is a statement on polygons. We need $y$ and $y + \varepsilon x$ to be vectors $h(K)$ of members. For the rectangles, $y = (-1, -1, 0, 0)$ has $Q(y, y) = 1 > 0$, but $y \notin H$.
2. In the order $e_1, -e_1, e_2, -e_2, e_3, -e_3$ of the normals, $(Me_1)_1 = M_{11} = 0$ and $(Me_3)_1 = M_{13} = 1$, since the third normal $e_2$ is a neighbour of $e_1$.
3. Step 3. Without a connected graph, $M$ splits into blocks, and each block has its own positive eigenvector. Then $1$ need not be simple, and two positive eigenvalues can occur.
:::

::: answer chk:alfe-general

1. No: $2^2 = 4 \ge 1 \cdot 3$, but $3^2 = 9 < 2 \cdot 5$.
2. $W_0 = 1$, $W_1 = 2$ and $W_2 = \pi$, so $W_1^2 \ge W_0 W_2$ reads $4 \ge \pi$.
3. A limit of strict inequalities can be an equality, and the proof gives no control on the difference of the two sides.
:::

::: answer chk:alfe-discriminants

1. Each of the $6$ terms is $\det[e_1 | e_2 | e_3] = 1$, so $3! \, D(I, I, I) = 6$ and $D(I, I, I) = 1 = \det I$.
2. $D(E_1, E_2, I) = \frac13 D(\operatorname{diag}(1, 0), I_2) = \frac13 \cdot \frac12 = \frac16$, since $D(X, I_2) = \operatorname{tr}(X)/2$.
3. The diagonal matrix of $b_1$ plays the part of $X$, which may be any symmetric matrix. The matrix of $b_2$ plays the part of $Y$, which must be positive semidefinite.
:::

::: answer chk:alfe-orders

1. $K_s = [0, s] \times [s, 1]$ in the coordinates $t_0, t_2$, with the area $s(1 - s)$. The only extension is $0, 1, 2$, so $N = (0, 1, 0)$, and the formula gives $N_2 \, s(1 - s)/(1! \, 1!) = s(1 - s)$.
2. Put $z$ in place $i$ and the others in any order: $N_i = (n - 1)!$ for all $i$.
3. The maps divide by $s$ and by $1 - s$. For $s = 0$ and $s = 1$ the claim is $K_0 = K_0$ and $K_1 = K_1$.
:::

::: answer chk:alfe-equality

1. $(1 + 1)^3 - \frac16 = \frac{47}{6}$.
2. $(1, 0, 0)$ is a $1$-extreme normal, since one coordinate is $0$. The vector $(1, 1, 1)/\sqrt 3$ is not; it is the sum of the independent normals $e_k/\sqrt 3$ at the vertex $(1, 1, 1)$.
3. Yes. All $N_i$ are $(n - 1)!$, so $N_i^2 = N_{i-1} N_{i+1}$ for all $i$, as (b) of [@shenfeldvanhandel2023, Theorem 15.3] predicts.
:::
