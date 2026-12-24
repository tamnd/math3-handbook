---
title: The theorem
---

Gromov found a proof that needs a map from the set to the ball and the divergence theorem. The map is the one that Knothe used for convex bodies in 1957 [@knothe1957]. Section 5.1 of [@fusco2015] gives a variant with another map.

Here is the idea. Let $T$ map $E$ to the unit ball such that all volumes are multiplied by the same number, $\det DT = \frac{\omega_n}{|E|}$. Suppose that $DT$ is triangular with positive entries on the diagonal. The divergence is the sum of these entries and the determinant is their product. So the inequality of the means gives $\operatorname{div} T \ge n (\det DT)^{1/n}$. Because $|T| \le 1$, the divergence theorem gives
$$ P(E) \ge \int_{\partial^*E} T \cdot \nu_E \, d\mathcal{H}^{n-1} = \int_E \operatorname{div} T \, dx \ge n \Big( \frac{\omega_n}{|E|} \Big)^{1/n} |E| = n \omega_n^{1/n} |E|^{(n-1)/n} . $$ {#eq:isop-formal}
The middle step is a gap: the triangular map of a set need not be continuous. We will use functions of class $C^1$ in place of sets, and come back to sets at the end.

## The triangular map

::: definition def:isop-knothe (Knothe map)
Let $f$ be a probability density on $\mathbb{R}^n$, and let $f_k(x_1, \dots, x_k)$ be its integral over the variables $x_{k+1}, \dots, x_n$. So $f_n = f$, and we set $f_0 = 1$. Where $f_{k-1} > 0$ let
$$ S_k(x) = \frac{1}{f_{k-1}(x_1, \dots, x_{k-1})} \int_{-\infty}^{x_k} f_k(x_1, \dots, x_{k-1}, s) \, ds , \qquad S_f = (S_1, \dots, S_n) . $$ {#eq:isop-knothe}
If $g$ is a second density, then the **Knothe map** from $f$ to $g$ is the map $T$ on $\{f > 0\}$ with $S_g \circ T = S_f$, if there is exactly one.
:::

The number $S_k$ depends only on $x_1, \dots, x_k$. It is the part of the mass to the left of $x_k$ on the line on which $x_1, \dots, x_{k-1}$ are fixed.

::: lemma lem:isop-knothe (The map to the cube)
Let $f \in C_c^1(\mathbb{R}^n)$ with $f \ge 0$ and $\int f = 1$, and let $\Omega = \{f > 0\}$. Then $S_f \colon \Omega \to (0, 1)^n$ is of class $C^1$. Its derivative is lower triangular with positive entries on the diagonal, and $\det DS_f = f$. If $\Omega$ is convex, then $S_f$ is a bijection onto $(0, 1)^n$ with an inverse of class $C^1$.
:::

::: proof
We can differentiate under the integral sign, so $f_k \in C_c^1(\mathbb{R}^k)$. For $x \in \Omega$ the function $f$ is positive near $x$, so $f_k(x_1, \dots, x_k) > 0$. Hence $S_k$ is of class $C^1$ on $\Omega$. The function $s \mapsto f_k(x_1, \dots, x_{k-1}, s)$ has the integral $f_{k-1}(x_1, \dots, x_{k-1})$ and is positive near $x_k$. So $0 < S_k < 1$. We have $\partial_k S_k = \frac{f_k}{f_{k-1}} > 0$, and $\partial_j S_k = 0$ for $j > k$. The product of the diagonal entries is $\frac{f_n}{f_0} = f$.

Let $\Omega$ be convex. The set $\{f_k > 0\}$ is the projection of $\Omega$ to the first $k$ coordinates, so it is open and convex. Fix $q \in (0, 1)^n$, and suppose that $x_1, \dots, x_{k-1}$ are found with $f_{k-1}(x_1, \dots, x_{k-1}) > 0$. The numbers $s$ with $f_k(x_1, \dots, x_{k-1}, s) > 0$ form an open interval, and on it $S_k$ increases strictly from $0$ to $1$. So exactly one $x_k$ in it gives the value $q_k$. After $n$ steps we have the only $x \in \Omega$ with $S_f(x) = q$. The inverse is of class $C^1$ by @thm:bder-inverse-function.
:::

::: example ex:isop-knothe (From a triangle to a square)
Let $f = 2$ on the triangle $\Omega = \{0 < y < x < 1\}$ and $f = 0$ elsewhere. Then $f_1(x) = 2x$ on $(0, 1)$. So $S_1 = \int_0^x 2s \, ds = x^2$ and $S_2 = \frac{1}{2x} \int_0^y 2 \, ds = \frac yx$. The Knothe map to the uniform density of the unit square is
$$ T(x, y) = \Big( x^2, \ \frac yx \Big) , \qquad DT = \begin{pmatrix} 2x & 0 \\ -y/x^2 & 1/x \end{pmatrix} , \qquad \det DT = 2 . $$ {#eq:isop-triangle-map}
The inverse is $(p, q) \mapsto (\sqrt p, q \sqrt p)$. The divergence $2x + \frac1x$ is at least $2\sqrt2 = 2 (\det DT)^{1/2}$, with equality only for $x = \frac{1}{\sqrt2}$. At the vertex $0$ the map has no limit: the points $(x, cx)$ with $0 < c < 1$ go to $(x^2, c)$, so they tend to $(0, c)$. The whole left side of the square belongs to the vertex, as @fig:isop-knothe shows. The map is bounded and its derivative is not.
:::

::: figure fig:isop-knothe {fig=n20-isop-knothe width=0.95}
The Knothe map of @ex:isop-knothe. (a) Curves in the triangle: vertical segments and rays from the vertex. (b) Their images are the lines of a grid in the square. All cells of (a) have the same area.
:::

For sets with jumps the map itself jumps. Let $E = ((0, 1] \times (0, 1)) \cup ((1, 2) \times (0, 2))$ with a constant density. The section over $x$ has the length $1$ for $x \le 1$ and $2$ for $x > 1$. So $S_2 = y$ on the left and $S_2 = \frac y2$ on the right, and $S_f$ is not continuous on the segment between the two parts.

## The inequality for functions

The next proposition has an open convex set $K$ in place of the ball. Section 7.8 uses it for other sets than balls. Let $h_K(y) = \sup_{x \in K} x \cdot y$ be the *support function* of $K$. For the unit ball it is $|y|$.

::: proposition prop:isop-functions (An inequality for functions)
Let $K \subset \mathbb{R}^n$ be open, bounded and convex with $0 \in K$. Let $u \in C_c^1(\mathbb{R}^n)$ with $u \ge 0$, and let $p = \frac{n}{n-1}$. Then
$$ n |K|^{1/n} \, \lVert u \rVert_p \le \int_{\mathbb{R}^n} h_K(-\nabla u) \, dx . $$ {#eq:isop-functions}
:::

::: proof
Both sides are multiplied by $c$ if we take $cu$ with $c > 0$, and for $u = 0$ the claim holds. So let $\int u^p = 1$.

*Step 1: the densities.* Because $p > 1$, the function $f = u^p$ is in $C_c^1(\mathbb{R}^n)$, and $\int f = 1$. Let $\Omega = \{u > 0\}$. Let $0 < \delta < 1$. We construct a density $g \in C_c^1(\mathbb{R}^n)$ with $\{g > 0\} = K$ and $g \le \frac{1 + \delta}{|K|}$. Let $K_1 \subset K_2 \subset \cdots$ be compact sets with union $K$, and let $\zeta_j \in C_c^\infty(K)$ with $0 \le \zeta_j \le 1$ and $\zeta_j = 1$ on $K_j$. Take $c_j > 0$ with $\sum_j c_j = 1$ and $\sum_j c_j \sup |\nabla \zeta_j| < \infty$. Then $G = \sum_j c_j \zeta_j$ is of class $C^1$, $0 \le G \le 1$, and $G > 0$ exactly on $K$. We choose $c_1$ near $1$ and $|K_1|$ near $|K|$ such that $\int G \ge c_1 |K_1| \ge \frac{|K|}{1 + \delta}$. Let $g = G / \int G$.

*Step 2: the map.* By @lem:isop-knothe the Knothe map $T = S_g^{-1} \circ S_f \colon \Omega \to K$ is of class $C^1$. Its derivative is a product of lower triangular matrices with positive diagonals, so it has this form too. From $S_g \circ T = S_f$ we get $g(T) \det DT = f$. Hence
$$ \det DT \ge \frac{|K|}{1 + \delta} \, u^p , \qquad \operatorname{div} T \ge n (\det DT)^{1/n} \ge n \Big( \frac{|K|}{1 + \delta} \Big)^{1/n} u^{p/n} . $$ {#eq:isop-divergence-bound}
Here @prop:lag-am-gm is used for the $n$ diagonal entries.

*Step 3: the integral.* Let $\varepsilon > 0$. The field $(u - \varepsilon)^+ \, T$, extended by $0$, is Lipschitz. Its support lies in the compact set $\{u \ge \varepsilon\} \subset \Omega$. So the integral of its divergence is $0$, and
$$ \int (u - \varepsilon)^+ \operatorname{div} T \, dx = \int_{\{u > \varepsilon\}} T \cdot (-\nabla u) \, dx \le \int h_K(-\nabla u) \, dx , $$
because $T(x) \in K$ and $h_K \ge 0$. We insert @eq:isop-divergence-bound and let $\varepsilon \to 0$. Since $1 + \frac pn = p$, monotone convergence gives
$$ n \Big( \frac{|K|}{1 + \delta} \Big)^{1/n} \int u^p \, dx \le \int h_K(-\nabla u) \, dx . $$
Let $\delta \to 0$.
:::

::: theorem thm:isop-inequality (Isoperimetric inequality)
Let $E \subset \mathbb{R}^n$ be measurable with $|E| < \infty$. Then
$$ P(E) \ge n \omega_n^{1/n} \, |E|^{(n-1)/n} . $$ {#eq:isop-inequality}
For a ball there is equality.
:::

::: proof
We may assume that $P(E) < \infty$. The proof of @cor:fper-smooth-sets gives functions $w_j \in C_c^\infty(\mathbb{R}^n)$ with values in $[0, 1]$, $\int |w_j - 1_E| \to 0$ and $\limsup_j \int |\nabla w_j| \le P(E)$. For the unit ball $K$ @eq:isop-functions says $n \omega_n^{1/n} \lVert w_j \rVert_p \le \int |\nabla w_j|$. For a subsequence $w_j \to 1_E$ almost everywhere. So by Fatou's lemma $n \omega_n^{1/n} |E|^{1/p} \le P(E)$. For a ball of radius $r$ both sides are $n \omega_n r^{n-1}$.
:::

This is the **sharp isoperimetric inequality**. *Sharp* means that no larger constant is possible.

## The sets with equality

::: theorem thm:isop-equality (Only balls)
Let $E \subset \mathbb{R}^n$ be measurable with $0 < |E| < \infty$ and equality in @eq:isop-inequality. Then there is a ball $B$ with $|E \Delta B| = 0$.
:::

The idea is due to De Giorgi: symmetrization cannot make $E$ better, so the case of equality in @thm:isop-steiner holds in each direction. @fig:isop-equality shows a set whose sections are right in one direction and which is still not best.

::: figure fig:isop-equality {fig=n20-isop-equality width=0.95}
(a) The unit disc with its vertical chords and their midpoints. (b) A set with chords of the same lengths, but with the midpoints on the curve $y = 0.35 \sin 2x$. The areas are equal, and the perimeter of the second set is larger.
:::

::: proof
*Step 1: intervals.* Let $E^s$ be the symmetrization of $E$ in some direction. By @thm:isop-steiner and @eq:isop-inequality for $E^s$ we have $P(E^s) \le P(E) \le P(E^s)$. So in every direction almost every section of $E$ is an interval, up to a null set.

*Step 2: convexity.* Let $E$ be a Borel set, and fix $0 < s < 1$. We claim that
$$ (1 - s) x + s y \in E \qquad \text{for almost every } (x, y) \in E \times E . $$ {#eq:isop-almost-convex}
Let $M$ be the set of the pairs in $E \times E$ for which this is false. We write $y = x + \rho \theta$ in polar coordinates (@thm:cvar-polar) and use Tonelli's theorem. It is enough to show for each direction $\theta$ that on almost every line in this direction the set of the pairs $(a, b) \in \mathbb{R}^2$ that belong to $M$ is a null set. Let the section on the line be an interval $J$ up to a null set. Then almost every pair of its points is in $J \times J$, so $(1 - s) a + s b \in J$. The pairs for which this point is in the null set $J \setminus E$ form a null set. This proves @eq:isop-almost-convex.

Now let $x_0, y_0$ be points of density $1$ of $E$, and $c = (1 - s) x_0 + s y_0$. For $h, k \in B(0, r)$ let
$$ x = x_0 + h - s k , \qquad y = y_0 + h + (1 - s) k , \qquad \text{so} \quad (1 - s) x + s y = c + h . $$
The linear map $(h, k) \mapsto (x - x_0, y - y_0)$ has the determinant $1$. So for almost every pair $(h, k)$ with $c + h \notin E$ we have $x \notin E$ or $y \notin E$. For fixed $k$ the $h$ with $x \notin E$ have at most the measure $|B(x_0, 2r) \setminus E| = o(r^n)$, and the same holds for $y$. So
$$ |B(c, r) \setminus E| \cdot |B(0, r)| \le o(r^n) \cdot |B(0, r)| , $$
and $c$ is a point of density $1$. Hence $E^{(1)}$ is convex, and $|E \Delta E^{(1)}| = 0$ by @thm:ldiff-density.

A convex set of positive measure is not contained in a hyperplane, so it has interior points. Let $K$ be the interior of $E^{(1)}$. If $B(q, r) \subset K$, then for $\lambda > 1$ the closure of $K$ is in $q + \lambda (K - q)$. So $|\partial K| = 0$ and $|E \Delta K| = 0$. The set $K$ is bounded: with $B(q, r)$ and a point $x$ it contains their convex hull, whose volume is at least $\frac{\omega_{n-1}}{n} r^{n-1} |x - q|$.

*Step 3: a symmetry in each direction.* Take the direction $e_n$. There are a bounded open convex set $D \subset \mathbb{R}^{n-1}$ and functions $a < b$ on $D$ with
$$ K = \{ (z, t) : z \in D, \ a(z) < t < b(z) \} , $$ {#eq:isop-two-functions}
where $a$ is convex and $b$ is concave. They are bounded. A convex function with $|a| \le m$ has at most the slope $\frac{2m}{r}$ at points whose distance from $\partial D$ is more than $r$, since we can extend a chord by the length $r$. So $a$ and $b$ are locally Lipschitz. Let $v = b - a$ on $D$ and $v = 0$ elsewhere.

Let $D'$ be an open convex set with compact closure in $D$. There $a$ and $b$ are Lipschitz, and we can use @exr:fper-graph near each of the two graphs. Now let $D'$ increase to $D$. We get $P(K; D \times \mathbb{R}) = \int_D \big( \sqrt{1 + |\nabla a|^2} + \sqrt{1 + |\nabla b|^2} \big) \, dz$. By @lem:isop-sections $P(K; W \times \mathbb{R}) \ge |Dv|(\partial D)$ for each open $W \supset \partial D$. If these sets $W$ decrease to $\partial D$, then we get $P(K; \partial D \times \mathbb{R}) \ge |Dv|(\partial D)$. Part 2 of the lemma gives a bound for $K^s$. The boundary $\partial D$ is a null set, and on $D$ the measure $Dv$ has the density $\nabla v$. So
$$ P(K^s) \le \int_D \sqrt{4 + |\nabla v|^2} \, dz + |Dv|(\partial D) . $$
Since $P(K^s) = P(K)$, we find
$$ \int_D \Big( \sqrt{1 + |\nabla a|^2} + \sqrt{1 + |\nabla b|^2} - \sqrt{4 + |\nabla b - \nabla a|^2} \Big) \, dz \le 0 . $$ {#eq:isop-strict}
The two vectors $(1, -\nabla a)$ and $(1, \nabla b)$ have the sum $(2, \nabla b - \nabla a)$. So the integrand is at least $0$ by the triangle inequality. It is $0$ only if the vectors are parallel, that is for $-\nabla a = \nabla b$. Hence $\nabla(a + b) = 0$ almost everywhere on $D$. By @prop:esb-constant $a + b$ is a constant $2c$, and $K$ is symmetric to the hyperplane $\{t = c\}$.

*Step 4: a ball.* For each direction $\theta$ the set $K$ is symmetric to a hyperplane orthogonal to $\theta$. This hyperplane contains the center of mass of $K$. We put the center of mass at $0$. So each reflection in a hyperplane through $0$ maps $K$ to itself. If $|x| = |y|$ and $x \ne y$, then the reflection with the normal $x - y$ maps $x$ to $y$ (@prop:orth-householder-target). So with $x$ the set $K$ contains the whole sphere of radius $|x|$, and by convexity the ball that it bounds. An open bounded set with this property is an open ball $B(0, r)$.
:::

::: check chk:isop-inequality
1. Which inequality in @eq:isop-formal is an equality for a ball $E$ of radius $r$ and the map $T(x) = \frac xr$?
2. Compute $S_f$ for the uniform density of the unit square and for the density $f(x, y) = 4xy$ on it.
3. Why does the proof of @thm:isop-equality not use a set of least perimeter?
:::
