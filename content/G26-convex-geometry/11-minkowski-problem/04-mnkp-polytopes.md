---
title: Polytopes with given facets
---

## The statement

Minkowski solved the problem for polytopes first. A measure with finite support is a list of normals and areas, and the two conditions of Section 11.2 become conditions on this list.

::: theorem thm:mnkp-polytopes (Minkowski's theorem for polytopes) {lean="none: Mathlib has no faces of polytopes and no surface area measure"}
Let $n \ge 2$, let $u_1, \dots, u_m$ be distinct unit vectors in $\mathbb{R}^n$ that span $\mathbb{R}^n$, and let $a_1, \dots, a_m > 0$ with
$$ \sum_{i=1}^m a_i u_i = 0 . $$ {#eq:mnkp-balance}
Then there is a polytope $P$ with interior points whose facets have exactly the outer normals $u_1, \dots, u_m$ and the areas $a_1, \dots, a_m$. That is, $S_P = \sum_i a_i \delta_{u_i}$. The polytope is unique up to a translation.
:::

By Section 11.2, the hypotheses are also necessary. Uniqueness is @thm:mnkp-uniqueness, so we prove existence. The proof has four steps.

1. For numbers $h = (h_1, \dots, h_m)$ form the polytope $P(h)$ with the normals $u_i$ and the support numbers $h_i$.
2. The volume $V(h)$ of $P(h)$ is of class $C^1$, and its partial derivatives are the facet areas.
3. Find the maximum of $V$ on the set where $\sum_i a_i h_i = 1$ and $h \ge 0$.
4. The rule of Lagrange makes the facet areas proportional to the $a_i$, and a dilation finishes the proof.

## Polytopes with fixed normals

Keep $u_1, \dots, u_m$ and $a_1, \dots, a_m$ as in @thm:mnkp-polytopes. For $h \in \mathbb{R}^m$ put
$$ P(h) = \{ x \in \mathbb{R}^n : \langle x, u_i \rangle \le h_i \text{ for } i = 1, \dots, m \}, \qquad V(h) = \operatorname{vol}(P(h)) , $$
and let $f_i(h) = |P(h) \cap H_i|_{n-1}$, where $H_i = \{ x : \langle x, u_i \rangle = h_i \}$. Let $\Omega$ be the set of the $h$ for which $P(h)$ has interior points.

The set $P(h)$ is bounded. Let $x \in P(h)$. By @eq:mnkp-balance, for each $j$,
$$ a_j \langle x, u_j \rangle = - \sum_{i \ne j} a_i \langle x, u_i \rangle \ge - \sum_{i \ne j} a_i h_i , $$
so $|\langle x, u_j \rangle| \le c(h) = \max_j \big( |h_j| + a_j^{-1} \sum_i a_i |h_i| \big)$ for all $j$. Since the $u_j$ span $\mathbb{R}^n$, the function $x \mapsto \max_j |\langle x, u_j \rangle|$ is a norm, and it is at least $\gamma |x|$ for some $\gamma > 0$ on the compact unit sphere. So $|x| \le c(h)/\gamma$. A bounded intersection of finitely many closed half spaces is a polytope (@thm:pltp-main), so $P(h)$ is a polytope or empty.

For $h \in \Omega$ the facets of $P(h)$ are among the sets $P(h) \cap H_i$, by part 2 of @thm:pltp-facets, and a facet with the normal $u_i$ equals $P(h) \cap H_i$. If $u_i$ is not a facet normal, then $P(h) \cap H_i$ is empty or a face of dimension less than $n - 1$, and $f_i(h) = 0$. So @eq:mixv-polytope-measure gives
$$ S_{P(h)} = \sum_{i=1}^m f_i(h) \, \delta_{u_i}, \qquad h_{P(h)}(u_i) = h_i \text{ when } f_i(h) > 0 . $$ {#eq:mnkp-fixed-normals}
With @eq:mnkp-defining this gives, for $h \in \Omega$ and every convex body $Q$,
$$ n V(P(h)[n-1], Q) = \sum_i f_i(h) \, h_Q(u_i), \qquad n V(h) = \sum_i f_i(h) \, h_i . $$ {#eq:mnkp-sum-formula}

::: example ex:mnkp-square-volume (The square)
Take $u_1 = e_1$, $u_2 = e_2$, $u_3 = -e_1$, $u_4 = -e_2$. Then $P(h) = [-h_3, h_1] \times [-h_4, h_2]$ and $V(h) = (h_1 + h_3)(h_2 + h_4)$ when $h_1 + h_3 \ge 0$ and $h_2 + h_4 \ge 0$. The partial derivative $\partial V / \partial h_1 = h_2 + h_4$ is the length of the right edge, $f_1(h)$. The next lemma says that this holds for all normals.
:::

::: lemma lem:mnkp-volume-derivative (The derivative of the volume) {lean="none: Mathlib has no faces of polytopes and no mixed volumes"}
The set $\Omega$ is open, $h \mapsto P(h)$ is continuous on $\Omega$ in the Hausdorff metric, and $V$ is of class $C^1$ on $\Omega$ with
$$ \frac{\partial V}{\partial h_i}(h) = f_i(h) \qquad (i = 1, \dots, m) . $$
:::

::: proof
*Continuity.* Let $h \in \Omega$ and let $z$ be an interior point of $P(h)$. Then $\delta = \min_i (h_i - \langle z, u_i \rangle) > 0$. Let $g_i = h_i - \langle z, u_i \rangle$, so that $P(h) - z = P(g)$. Let $|h_i' - h_i| \le t < \delta$ for all $i$, and $g_i' = h_i' - \langle z, u_i \rangle$. Since $t \le (t/\delta) g_i$,
$$ (1 - t/\delta) g_i \le g_i' \le (1 + t/\delta) g_i \quad \text{for all } i . $$
Since $P(cg) = cP(g)$ for $c > 0$, this gives $(1 - t/\delta) P(g) \subseteq P(g') \subseteq (1 + t/\delta) P(g)$. So $P(h')$ has interior points, $\Omega$ is open, and the distance of $P(h')$ and $P(h)$ is at most $(t/\delta) \max_{x \in P(g)} |x|$, which tends to $0$ with $t$.

*The areas are continuous.* Let $h^k \to h$ in $\Omega$. By the continuity and part 5 of @thm:mixv-area-measure, $S_{P(h^k)} \to S_{P(h)}$ weakly. Let $r > 0$ be less than the distances $|u_i - u_j|$, $i \ne j$, and $\varphi_j(u) = \max(0, 1 - |u - u_j|/r)$. Then $\varphi_j$ is continuous, $\varphi_j(u_j) = 1$ and $\varphi_j(u_i) = 0$ for $i \ne j$. By @eq:mnkp-fixed-normals, $f_j(h^k) = \int \varphi_j \, dS_{P(h^k)} \to \int \varphi_j \, dS_{P(h)} = f_j(h)$.

*The derivative.* Let $h, h' \in \Omega$, $P = P(h)$ and $Q = P(h')$. By @eq:mnkp-sum-formula and $h_Q(u_i) \le h_i'$,
$$ n V(P[n-1], Q) = \sum_i f_i(h) h_Q(u_i) \le n V(h) + \sum_i (h_i' - h_i) f_i(h) , $$
$$ n V(Q[n-1], P) = \sum_i f_i(h') h_P(u_i) \le n V(h') - \sum_i (h_i' - h_i) f_i(h') . $$
Put $p = V(h)^{1/n}$, $q = V(h')^{1/n}$, $D = \frac1n \sum_i (h_i' - h_i) f_i(h)$ and $D' = \frac1n \sum_i (h_i' - h_i) f_i(h')$. Minkowski's first inequality (@thm:mixv-first) gives $V(P[n-1], Q) \ge p^{n-1} q$ and $V(Q[n-1], P) \ge q^{n-1} p$. So $p^{n-1} q \le p^n + D$ and $q^{n-1} p \le q^n - D'$, that is,
$$ \frac{D'}{q^{n-1}} \le q - p \le \frac{D}{p^{n-1}} . $$
Now put $h' = h + \varepsilon e_i$ with $\varepsilon \ne 0$ small. Then $D = \varepsilon f_i(h)/n$ and $D' = \varepsilon f_i(h + \varepsilon e_i)/n$. By continuity, $q \to p$ and $f_i(h + \varepsilon e_i) \to f_i(h)$ as $\varepsilon \to 0$. Dividing by $\varepsilon$ (and turning the inequalities for $\varepsilon < 0$) gives $(q - p)/\varepsilon \to f_i(h) / (n p^{n-1})$. Since $V(h') - V(h) = q^n - p^n = (q - p) \sum_{j=0}^{n-1} q^j p^{n-1-j}$, we get
$$ \frac{\partial V}{\partial h_i}(h) = \frac{f_i(h)}{n p^{n-1}} \cdot n p^{n-1} = f_i(h) . $$
The partial derivatives exist and are continuous on the open set $\Omega$, so $V$ is of class $C^1$ there (@thm:c1-implies-differentiable).
:::

## The proof of existence

::: proof
*The maximum.* Let $A = \{ h \in \mathbb{R}^m : h_i \ge 0 \text{ for all } i, \ \sum_i a_i h_i = 1 \}$, a compact simplex. Each $P(h)$ with $h \in A$ contains $0$. We show that $V$ is upper semicontinuous on $A$. Let $h^k \to h$ in $A$ and $t > 0$. For large $k$ we have $h^k \le h + t \mathbf{1}$, where $\mathbf{1} = (1, \dots, 1)$, so $V(h^k) \le V(h + t\mathbf{1})$. As $t \downarrow 0$, the sets $P(h + t\mathbf{1})$ decrease to $P(h)$, so their volumes tend to $V(h)$ (@thm:salg-continuity). So $\limsup_k V(h^k) \le V(h)$. An upper semicontinuous function on a compact set attains its maximum, at some $h^* \in A$. With $c = 1/\sum_i a_i$ the point $c\mathbf{1}$ lies in $A$, and $P(c\mathbf{1})$ contains the ball $cB$. So $V^* = V(h^*) \ge V(c\mathbf{1}) > 0$.

*A maximum in the interior.* Let $x_0$ be an interior point of $P(h^*)$ and $h_i' = h_i^* - \langle x_0, u_i \rangle$. Then $P(h') = P(h^*) - x_0$, so $V(h') = V^*$ and all $h_i' > 0$, since $0$ is an interior point of $P(h')$. By @eq:mnkp-balance, $\sum_i a_i h_i' = 1 - \langle x_0, \sum_i a_i u_i \rangle = 1$. So $h' \in A$, and $V$ has a maximum on $A$ at $h'$.

*Lagrange.* Let $U = \Omega \cap \{ h : h_i > 0 \text{ for all } i \}$, an open set that contains $h'$, and $g(h) = \sum_i a_i h_i$. The points of $U$ with $g(h) = 1$ lie in $A$, so $V$ has a local maximum at $h'$ on $\{ h \in U : g(h) = 1 \}$. The functions $V$ and $g$ are of class $C^1$ on $U$ by @lem:mnkp-volume-derivative, and $\nabla g = (a_1, \dots, a_m) \ne 0$. By @thm:lagrange-one-constraint there is a number $\lambda$ with $f_i(h') = \lambda a_i$ for all $i$. By @eq:mnkp-sum-formula,
$$ n V^* = \sum_i f_i(h') h_i' = \lambda \sum_i a_i h_i' = \lambda , $$
so $\lambda = n V^* > 0$.

*The dilation.* Put $P = \lambda^{-1/(n-1)} P(h')$. By @eq:mnkp-fixed-normals and part 4 of @prop:mnkp-area-measure, $S_P = \lambda^{-1} \sum_i \lambda a_i \delta_{u_i} = \sum_i a_i \delta_{u_i}$. All $a_i > 0$, so each $u_i$ is a facet normal of $P$.
:::

The problem of maximum has a meaning of its own. Let $Q$ be the solution. By @eq:mnkp-defining, $n V(Q[n-1], L) = \sum_i a_i h_L(u_i)$ for every convex body $L$, and this is $\sum_i a_i h_i$ for $L = P(h)$ when each $u_i$ is a facet normal. So the proof finds the body of largest volume for a fixed value of $V(Q[n-1], L)$. By @thm:mixv-first and its case of equality, this body is a dilate of $Q$, so the problem of maximum is Minkowski's first inequality read from the other side.

::: example ex:mnkp-triangle-max (The best numbers for a triangle)
Let $T = \operatorname{conv}\{ 0, (2, 0), (0, 1) \}$, with the normals $u_1 = (0, -1)$, $u_2 = (-1, 0)$, $u_3 = (1, 2)/\sqrt5$ and the edge lengths $a = (2, 1, \sqrt5)$ (@ex:mixv-triangle-measure). For $h \in A$,
$$ P(h) = \{ (x, y) : y \ge -h_1, \; x \ge -h_2, \; x + 2y \le \sqrt5 h_3 \} . $$
This is a right triangle with the corner $(-h_2, -h_1)$. Its horizontal leg has the length $\sqrt5 h_3 + 2h_1 + h_2 = 1$, and its vertical leg has the length $\frac12(\sqrt5 h_3 + h_2) + h_1 = \frac12$. So $V(h) = \frac14$ for every $h \in A$, and every point of $A$ is a maximum. The areas are $f(h) = (1, \frac12, \frac{\sqrt5}{2}) = \frac12 a$, so $\lambda = \frac12 = 2V^*$, and $P = 2P(h)$ is a translate of $T$.
:::

Here $V$ is constant on $A$ because three normals in the plane leave no freedom but translations, and $A$ has the dimension $2$ of the translations. With more normals, $A$ is larger than the set of translations, and $V$ has a true maximum. @fig:mnkp-level shows the five normals of @ex:mnkp-pentagon.

::: figure fig:mnkp-level {fig=g26-mnkp-level width=0.95}
(a) We use the normals and lengths of the pentagon of @ex:mnkp-pentagon. After a translation we can take $h_1 = h_5 = 0$, and $A$ becomes the triangle $a_2 h_2 + a_3 h_3 + a_4 h_4 = 1$, $h \ge 0$. The curves are the level curves of $V$ on this triangle, and the dot is the maximum. (b) Polygons $P(h)$ for three points of the triangle; the largest one is $P(h^*)$, a translate of $\lambda P$, where $P$ is the pentagon.
:::

A computer finds the maximum by steps along the gradient. The gradient of $V$ is the vector of the facet areas, and the step must stay on the hyperplane $\sum_i a_i h_i = 1$:
$$ h \leftarrow h + \tau \Big( f(h) - \frac{\langle f(h), a \rangle}{\langle a, a \rangle} a \Big) . $$
The function $V^{1/n}$ is concave on $\Omega$, since $P((1 - t)h + t k) \supseteq (1 - t) P(h) + t P(k)$ and the Brunn-Minkowski inequality (@thm:brmk-compact) applies. So each local maximum of $V$ on $A \cap \Omega$ is a maximum, and the steps do not stop at a false top. The Go program `examples/G26/minkowski` does this in $\mathbb{R}^3$, and @exr:mnkp-gradient asks you to run it.

::: check chk:mnkp-polytopes

1. For the normals $\pm e_1, \pm e_2$ and $a = (1, 2, 1, 2)$, find the maximum of $V$ on $A$ and the polytope $P$ of the proof.
2. Why does the proof translate $P(h^*)$ before it uses the rule of Lagrange?
3. Show that $V(h + \langle x, u \rangle) = V(h)$, where $(\langle x, u \rangle)_i = \langle x, u_i \rangle$, and differentiate in $x$. Which known fact do you get?
:::
