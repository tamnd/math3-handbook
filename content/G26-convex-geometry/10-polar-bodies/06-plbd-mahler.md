---
title: Mahler's conjectures
---

The Blaschke-Santaló inequality is an upper bound. Mahler asked for the least value of $\mathcal{P}$. He conjectured two lower bounds:
$$ \operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge \frac{4^n}{n!} \quad \text{if } K = -K , \qquad \mathcal{P}(K) \ge \frac{(n + 1)^{n+1}}{(n!)^2} \quad \text{for all } K . $$
The cube reaches the first bound and the simplex reaches the second. In space our program gives $\mathcal{P} = 10.666667$ for the cube, $7.111111 = 64/9$ for the simplex and $17.545963$ for the ball. In this section we prove the first bound for bodies with the symmetries of the cube, and we show that many bodies other than the cube reach it.

## Unconditional bodies

A convex body $K \subseteq \mathbb{R}^n$ is an **unconditional body** if $(\varepsilon_1 x_1, \dots, \varepsilon_n x_n) \in K$ for all $x \in K$ and all signs $\varepsilon_i = \pm 1$. Let $\mathbb{R}^n_+$ be the set of the points with $x_i \ge 0$ for all $i$, and let $K_+ = K \cap \mathbb{R}^n_+$.

Let $K$ be unconditional with interior points. Then $0$ is the mean of the $2^n$ reflections of an interior point, so $0 \in \operatorname{int} K$. The $2^n$ images of $K_+$ under the sign changes cover $K$ and meet only in coordinate hyperplanes, so $\operatorname{vol}(K) = 2^n \operatorname{vol}(K_+)$. By part 4 of @prop:plbd-polar-rules with the diagonal sign matrices, $K^\circ$ is unconditional too. For $x \in K$ let $|x|_+ = (|x_1|, \dots, |x_n|)$, which is in $K_+$. For $y \in \mathbb{R}^n_+$ we have $\langle x, y \rangle \le \langle |x|_+, y \rangle$, so
$$ y \in K^\circ_+ \iff y \in \mathbb{R}^n_+ \text{ and } \langle x, y \rangle \le 1 \text{ for all } x \in K_+ . $$ {#eq:plbd-plus}
The section $K \cap e_i^\perp$ is equal to the projection $K | e_i^\perp$: for $x \in K$ the reflection $x'$ of $x$ in $e_i^\perp$ is in $K$, and the projection of $x$ is the midpoint of $x$ and $x'$.

::: theorem thm:plbd-unconditional (Mahler's bound for unconditional bodies) {lean="none: Mathlib has no volume product"}
Let $K \subseteq \mathbb{R}^n$ be an unconditional body with interior points. Then $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge 4^n/n!$.
:::

Here is the plan of the proof, after Meyer [@meyer1986].

- From a point $x \in K_+$, cones over the faces $K_+ \cap e_i^\perp$ fill part of $K_+$. This puts a vector $y$ of face areas into $K^\circ_+$.
- The same cones for $K^\circ$ from the point $y$ give an inequality between the face areas of $K_+$ and of $K^\circ_+$.
- The faces are the positive parts of an unconditional body in dimension $n - 1$ and of its polar, so induction applies.

::: proof
We prove $\operatorname{vol}(K_+) \operatorname{vol}(K^\circ_+) \ge 1/n!$ by induction on $n$. Since $4^n = 2^n \cdot 2^n$, this is the claim. For $n = 1$, $K = [-p, p]$ and $\operatorname{vol}(K_+) \operatorname{vol}(K^\circ_+) = p \cdot p^{-1} = 1$.

Let $n \ge 2$, and let $a_i$ be the $(n - 1)$-dimensional volume of $F_i = K_+ \cap e_i^\perp$. Let $x \in K_+$, and let $C_i = \operatorname{conv}(\{ x \} \cup F_i)$. The section of $C_i$ at the distance $t$ from $e_i^\perp$ is a copy of $F_i$ scaled by $1 - t/x_i$, so @thm:fub-tonelli gives
$$ \operatorname{vol}(C_i) = \int_0^{x_i} \Big( 1 - \frac{t}{x_i} \Big)^{n-1} a_i \, dt = \frac{x_i a_i}{n} . $$
Let $I$ be the set of the $i$ with $x_i > 0$. A point $y = (1 - \lambda) x + \lambda f$ of $C_i$, with $f \in F_i$ and $i \in I$, has $y_i = (1 - \lambda) x_i$ and $y_j \ge (1 - \lambda) x_j$ for all $j$. So $y_i/x_i \le y_j/x_j$ for all $j \in I$. For $i \ne j$ in $I$, $C_i \cap C_j$ lies in the hyperplane $y_i/x_i = y_j/x_j$. Since $C_i \subseteq K_+$,
$$ \operatorname{vol}(K_+) \ge \sum_{i \in I} \operatorname{vol}(C_i) = \frac1n \sum_{i=1}^n x_i a_i . $$
This holds for all $x \in K_+$, so the vector $y$ with $y_i = a_i/(n \operatorname{vol}(K_+))$ is in $K^\circ_+$ by @eq:plbd-plus.

Let $b_i$ be the $(n - 1)$-dimensional volume of $K^\circ_+ \cap e_i^\perp$. The same argument for the unconditional body $K^\circ$ at the point $y \in K^\circ_+$ gives
$$ \operatorname{vol}(K^\circ_+) \ge \frac1n \sum_{i=1}^n y_i b_i = \frac{1}{n^2 \operatorname{vol}(K_+)} \sum_{i=1}^n a_i b_i . $$
Now $K \cap e_i^\perp$ is an unconditional body with interior points in $E = e_i^\perp$. Since it is equal to $K | e_i^\perp$, part 1 of @prop:plbd-sections gives $(K \cap E)^{\circ_E} = K^\circ \cap E$. The positive parts of these two bodies are $F_i$ and $K^\circ_+ \cap e_i^\perp$. So the induction hypothesis gives $a_i b_i \ge 1/(n - 1)!$, and
$$ \operatorname{vol}(K_+) \operatorname{vol}(K^\circ_+) \ge \frac{1}{n^2} \cdot \frac{n}{(n - 1)!} = \frac{1}{n!} . $$
:::

@fig:plbd-cones shows the cones for a body in the plane and for its polar.

::: figure fig:plbd-cones {fig=g26-plbd-cones width=0.8}
Left: the quarter $K_+$ of an unconditional body, a point $x$ and the two cones from $x$ over the faces on the axes. Right: the quarter of the polar, the point $y$ of face lengths and its two cones. The cones do not overlap.
:::

For the cube $[-1, 1]^n$ each $a_i$ is $1$, and $y = (1/n, \dots, 1/n)$ lies on the boundary of the simplex $K^\circ_+$. All inequalities in the proof are equalities.

## Hanner polytopes

Many bodies other than the cube reach the bound. Let $K \subseteq \mathbb{R}^k$ and $L \subseteq \mathbb{R}^l$ be convex bodies with $0$ in their interiors. We write $K \times L \subseteq \mathbb{R}^{k+l}$ for the product, and $K \oplus L$ for the convex hull of $(K \times \{ 0 \}) \cup (\{ 0 \} \times L)$.

The segment $[-1, 1]$ is a **Hanner polytope** in $\mathbb{R}^1$. If $H \subseteq \mathbb{R}^k$ and $H' \subseteq \mathbb{R}^l$ are Hanner polytopes, then $H \times H'$ and $H \oplus H'$ are Hanner polytopes in $\mathbb{R}^{k+l}$, and so is $TH$ for each invertible linear map $T$ of $\mathbb{R}^k$. The cube and the cross-polytope are Hanner polytopes.

::: proposition prop:plbd-hanner (Products, hulls and Hanner polytopes) {lean="none: Mathlib has no volume product"}
Let $K \subseteq \mathbb{R}^k$ and $L \subseteq \mathbb{R}^l$ be convex bodies with $0$ in their interiors. Then:

1. $(K \times L)^\circ = K^\circ \oplus L^\circ$ and $(K \oplus L)^\circ = K^\circ \times L^\circ$.
2. $\operatorname{vol}(K \times L) \operatorname{vol}((K \times L)^\circ) = \operatorname{vol}(K) \operatorname{vol}(K^\circ) \operatorname{vol}(L) \operatorname{vol}(L^\circ) \dfrac{k! \, l!}{(k + l)!}$.
3. Each Hanner polytope $H \subseteq \mathbb{R}^n$ satisfies $H = -H$, its polar is a Hanner polytope, and $\operatorname{vol}(H) \operatorname{vol}(H^\circ) = 4^n/n!$.
:::

::: proof
Part 1. The supremum of $\langle x_1, y_1 \rangle + \langle x_2, y_2 \rangle$ over $K \times L$ is $h_K(y_1) + h_L(y_2)$, so $(y_1, y_2) \in (K \times L)^\circ$ if and only if $h_K(y_1) + h_L(y_2) \le 1$. A point $\lambda (y_1', 0) + (1 - \lambda)(0, y_2')$ with $y_1' \in K^\circ$ and $y_2' \in L^\circ$ satisfies this. Conversely, let $\alpha = h_K(y_1)$ and $\beta = h_L(y_2)$ with $\alpha + \beta \le 1$. Since $0 \in \operatorname{int} K$, $\alpha = 0$ only for $y_1 = 0$, and the same holds for $\beta$. If $\alpha, \beta > 0$, then
$$ (y_1, y_2) = \alpha \, (y_1/\alpha, 0) + \beta \, (0, y_2/\beta) + (1 - \alpha - \beta) \, (0, 0) $$
is in $K^\circ \oplus L^\circ$, and the other cases are similar. The second claim follows from the first for $K^\circ$ and $L^\circ$ and from @thm:plbd-bipolar.

Part 2. By @thm:fub-tonelli, $\operatorname{vol}(K \times L) = \operatorname{vol}(K) \operatorname{vol}(L)$. By part 1, and by part 1 of @prop:plbd-radial for $K^\circ$ and $L^\circ$ with @thm:plbd-bipolar, $(K \times L)^\circ$ is the set of the $(y_1, y_2)$ with $\| y_1 \|_{K^\circ} + \| y_2 \|_{L^\circ} \le 1$. Its section at $y_1 \in K^\circ$ is $(1 - \| y_1 \|_{K^\circ}) L^\circ$. With polar coordinates (@thm:cvar-polar) and part 3 of @prop:plbd-radial, $\int_{K^\circ} \phi(\| y \|_{K^\circ}) \, dy = k \operatorname{vol}(K^\circ) \int_0^1 \phi(s) s^{k-1} \, ds$ for continuous $\phi$. So
$$ \operatorname{vol}((K \times L)^\circ) = \operatorname{vol}(L^\circ) \, k \operatorname{vol}(K^\circ) \int_0^1 (1 - s)^l s^{k-1} \, ds = \operatorname{vol}(K^\circ) \operatorname{vol}(L^\circ) \frac{k! \, l!}{(k + l)!} , $$
where $l$ integrations by parts give the value of the integral.

Part 3. We use induction on the construction. For $[-1, 1]$ the claims hold, with the product $2 \cdot 2 = 4$. Part 1 and part 4 of @prop:plbd-polar-rules show that the polars of $H \times H'$, $H \oplus H'$ and $TH$ are $H^\circ \oplus H'^\circ$, $H^\circ \times H'^\circ$ and $(T^{\mathsf T})^{-1} H^\circ$, which are Hanner polytopes. By part 2, the product body has
$$ \frac{4^k}{k!} \cdot \frac{4^l}{l!} \cdot \frac{k! \, l!}{(k + l)!} = \frac{4^{k+l}}{(k + l)!} . $$
The body $H \oplus H'$ is the polar of the product $H^\circ \times H'^\circ$ of Hanner polytopes, so it has the same value. A linear map does not change the value. Symmetry is clear at each step.
:::

::: example ex:plbd-hanner-four (A Hanner polytope in four dimensions)
Let $I = [-1, 1]$, and let $O_3$ be the cross-polytope in $\mathbb{R}^3$. The prism $I \times O_3$ has $2 \cdot 6 = 12$ vertices and $2 + 8 = 10$ facets, so it is neither the cube ($16$ vertices) nor the cross-polytope ($8$ vertices), and no linear map changes these numbers. Its volume is $2 \cdot \frac43 = \frac83$. By part 2, its polar $I \oplus [-1, 1]^3$ has the volume $2 \cdot 8 \cdot \frac{1! \, 3!}{4!} = 4$, and the product is $\frac{32}{3} = \frac{4^4}{4!} = 10.666667$, the value of the cube. Our program finds the same two volumes from the vertices.
:::

In $\mathbb{R}^3$ the construction gives only the cube and the cross-polytope, up to linear maps, since $I \times (I \oplus I)$ is a prism over a square and $I \oplus (I \times I)$ is a double pyramid over a square. @fig:plbd-hanner shows the two.

::: figure fig:plbd-hanner {fig=g26-plbd-hanner width=0.7}
The two Hanner polytopes in space: the cube $I \times I \times I$ and the cross-polytope $I \oplus I \oplus I$. Each one is the polar of the other.
:::

::: check chk:plbd-mahler

1. Check @eq:plbd-plus for the square $[-1, 1]^2$ and the point $y = (\frac12, \frac12)$.
2. Use part 2 of @prop:plbd-hanner to compute $\operatorname{vol}(K) \operatorname{vol}(K^\circ)$ for the cylinder $K = B_2 \times [-1, 1]$ in $\mathbb{R}^3$, where $B_2$ is the unit disc.
3. Why must $x$ lie in $K_+$, and not only in $K$, in the proof of @thm:plbd-unconditional?
:::
