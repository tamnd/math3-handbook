---
title: Polytopes with one fan
---

## A class of polytopes

The proof of the inequality works first on polytopes that have the same facet normals and the same combinatorics. In this section $n \ge 1$.

::: definition def:alfe-class (The class of a simple polytope) {lean="none: Mathlib has no normal fan"}
Let $P_0 \subseteq \mathbb{R}^n$ be a simple polytope with interior points. The class of $P_0$ is the set $\mathcal{C}$ of all polytopes in $\mathbb{R}^n$ that are strongly isomorphic to $P_0$ (@def:pltp-strongly-isomorphic). Write $U(P_0) = \{u_1, \dots, u_m\}$, and for a polytope $K \in \mathcal{C}$ let $h(K) = (h_K(u_1), \dots, h_K(u_m)) \in \mathbb{R}^m$ be its vector of facet numbers.
:::

::: proposition prop:alfe-class (Members of a class) {lean="none: Mathlib has no normal fan"}
Let $\mathcal{C}$ be the class of $P_0$.

1. Each $K \in \mathcal{C}$ is simple, has interior points and the normal fan of $P_0$, and $U(K) = \{u_1, \dots, u_m\}$.
2. Each $K \in \mathcal{C}$ is $K = \{ x : \langle u_i, x \rangle \le h_K(u_i), \ i = 1, \dots, m \}$. So $h(K)$ determines $K$.
3. If $K, L \in \mathcal{C}$, $\alpha, \beta > 0$ and $z \in \mathbb{R}^n$, then $\alpha K + \beta L + z \in \mathcal{C}$ and $h(\alpha K + \beta L + z) = \alpha h(K) + \beta h(L) + t(z)$, where $t(z) = (\langle u_1, z \rangle, \dots, \langle u_m, z \rangle)$.
:::

::: proof

1. $\dim K = \dim F(K, 0) = \dim F(P_0, 0) = n$. By @prop:pltp-strong-fan, $K$ has the fan of $P_0$, and by @lem:pltp-simple-fan it is simple. A face $F(K, u)$ is a facet exactly when $\dim F(K, u) = n - 1$, that is, when $F(P_0, u)$ is a facet. So $U(K) = U(P_0)$.
2. This is @thm:pltp-facets, part 1, with $A = \mathbb{R}^n$.
3. The fan of $\alpha K$ is the fan of $K$, and a translation does not change normal cones. By @prop:pltp-fan, part 2, the cones of a fan are the least cones that contain the vectors $u$. By @prop:pltp-sum, part 3, the least cone of $\mathcal{N}(\alpha K + \beta L)$ that contains $u$ is the meet of the least cones of $\mathcal{N}(K)$ and $\mathcal{N}(L)$ that contain $u$, and these two cones are equal. So $\alpha K + \beta L + z$ has the fan of $P_0$, and it lies in $\mathcal{C}$ by @prop:pltp-strong-fan. The formula for $h$ is @prop:cbod-support-rules.
:::

The rectangles of Section 7.1 form the class of $P_0 = [0, 1]^2$, with $u_1 = e_1$, $u_2 = e_2$, $u_3 = -e_1$ and $u_4 = -e_2$. The rectangle $[0, a] \times [0, b]$ has $h = (a, b, 0, 0)$, and a general member has $h = (h_1, h_2, h_3, h_4)$ with $h_1 + h_3 > 0$ and $h_2 + h_4 > 0$.

@fig:alfe-class shows a pentagon $K$ and the polytope that we get when we move one facet line outward by a small amount. It has the same normals and the same fan, so it lies in the class of $K$. For the regular pentagon the edge of the moved line gets shorter. If we move the line too far, this edge shrinks to a point, and the polygon becomes a quadrilateral, which is not in the class.

::: figure fig:alfe-class {fig=g26-alfe-class width=0.9}
(a) A pentagon $K$ (thick) and the pentagon of the same class that we get when one edge line moves outward (thin). (b) When the edge line moves too far, its own edge shrinks to a point: the quadrilateral has fewer edges and leaves the class.
:::

## The space of facet numbers

::: lemma lem:alfe-strong-space (The cone of facet numbers) {lean="none: Mathlib has no normal fan"}
Let $\mathcal{C}$ be the class of $P_0$, and let $H = \{ h(K) : K \in \mathcal{C} \} \subseteq \mathbb{R}^m$. Then $H$ is an open convex cone, and each $x \in \mathbb{R}^m$ is a difference $x = a - b$ with $a, b \in H$.
:::

::: proof
By @prop:alfe-class, part 3, $H$ is closed under sums and positive multiples, so it is a convex cone. Let $K \in \mathcal{C}$ and $h = h(K)$, and write $K$ with its facet rows as in part 2. By @prop:pltp-simple-stable there is a $\delta > 0$ such that for $|t_i| < \delta$ the polytope $K(t) = \{ x : \langle u_i, x \rangle \le h_i + t_i \}$ has the fan of $K$ and each row gives a facet with the normal $u_i$. So $K(t) \in \mathcal{C}$ by @prop:pltp-strong-fan, and $h_{K(t)}(u_i) = h_i + t_i$, since the facet lies in the hyperplane $\langle u_i, x \rangle = h_i + t_i$. So $h + t \in H$ for all small $t$, and $H$ is open. For $x \in \mathbb{R}^m$ choose $\varepsilon > 0$ with $h + \varepsilon x \in H$. Then $x = (h + \varepsilon x)/\varepsilon - h/\varepsilon$, and both terms lie in the cone $H$.
:::

Mixed volumes of members of $\mathcal{C}$ depend only on their vectors of facet numbers, and they are linear in each body for positive factors (@thm:mixv-rules). The lemma turns them into a multilinear form.

::: proposition prop:alfe-multilinear (Mixed volumes as a form) {lean="none: Mathlib has no mixed volumes"}
Let $\mathcal{C}$ be the class of $P_0$. There is exactly one symmetric $n$-linear form $V$ on $\mathbb{R}^m$ with $V(h(K_1), \dots, h(K_n)) = V(K_1, \dots, K_n)$ for all $K_1, \dots, K_n \in \mathcal{C}$. Also $V(x_1, \dots, x_{n-1}, t(z)) = 0$ for all $x_j \in \mathbb{R}^m$ and $z \in \mathbb{R}^n$.
:::

::: proof
First let $g : H \to \mathbb{R}$ satisfy $g(a + b) = g(a) + g(b)$ and $g(\alpha a) = \alpha g(a)$ for $a, b \in H$ and $\alpha > 0$. We claim that $g$ has exactly one linear extension $\tilde g$ to $\mathbb{R}^m$. A linear extension must satisfy $\tilde g(a - b) = g(a) - g(b)$, so there is at most one, and by @lem:alfe-strong-space this formula defines $\tilde g$ on all of $\mathbb{R}^m$. It does not depend on the choice of $a$ and $b$: if $a - b = a' - b'$, then $a + b' = a' + b$, so $g(a) + g(b') = g(a') + g(b)$. The map $\tilde g$ is additive, $\tilde g(-x) = -\tilde g(x)$, and $\tilde g(\alpha x) = \alpha \tilde g(x)$ for $\alpha > 0$. So it is linear.

By @prop:alfe-class, part 2, the function $(h(K_1), \dots, h(K_n)) \mapsto V(K_1, \dots, K_n)$ is well defined on $H^n$, and by @thm:mixv-rules, part 2, it satisfies the hypothesis on $g$ in each slot. Extend it in the first slot with the other slots fixed in $H$. The result is linear in the first slot on $\mathbb{R}^m$ and still satisfies the hypothesis in the other slots, so we can extend it in the second slot, and so on. Two $n$-linear forms that agree on $H^n$ agree everywhere, since we can write each argument as a difference of vectors in $H$ and expand. This gives uniqueness, and with @thm:mixv-rules, part 1, symmetry. Finally $h(K_n + z) = h(K_n) + t(z)$, and part 3 of @thm:mixv-rules gives $V(h(K_1), \dots, h(K_{n-1}), t(z)) = 0$ for $K_j \in \mathcal{C}$. By linearity this holds for all $x_j$.
:::

We write $V(x_1, \dots, x_n)$ for this form, and $V(x, y, C_3, \dots, C_n)$ when some arguments are $h(C_j)$ with $C_j \in \mathcal{C}$. The form depends on the class. For the rectangles,
$$ V(x, y) = \frac{(x_1 + x_3)(y_2 + y_4) + (x_2 + x_4)(y_1 + y_3)}{2} , $$
since $x_1 + x_3$ and $x_2 + x_4$ are the sides. So $2V(x, y) = x^{\mathsf T} M y$, where $M$ is the matrix of the cycle $1, 2, 3, 4$: $M_{ij} = 1$ if $i - j$ is odd and $M_{ij} = 0$ otherwise. Its eigenvalues are $2$, $0$, $0$ and $-2$. The vectors $t(z) = (z_1, z_2, -z_1, -z_2)$ fill the kernel, and on the other directions we see the form of Section 7.1.

## The facets of a class

The facets of the members of a class form classes one dimension lower. To describe them we need the neighbours of a facet. For $K \in \mathcal{C}$ let $F_i(K) = F(K, u_i)$, and let $I(x) = \{ i : \langle u_i, x \rangle = h_K(u_i) \}$ for $x \in K$. Since $K$ is simple, a vertex $v$ lies in exactly $n$ facets, so $I(v)$ has $n$ elements. By @prop:pltp-faces, part 4, the $u_k$ with $k \in I(v)$ span $\mathbb{R}^n$, so they form a basis.

::: lemma lem:alfe-facets (The facets of a class) {lean="none: Mathlib has no normal fan"}
Let $n \ge 2$, let $\mathcal{C}$ be the class of $P_0$, and let $\pi_i$ be the orthogonal projection to $u_i^\perp$. Call $i \ne j$ neighbours if $F_i(P_0) \cap F_j(P_0)$ has dimension $n - 2$, and let $J(i)$ be the set of neighbours of $i$.

1. For $K \in \mathcal{C}$ and $i \ne j$, the set $F_i(K) \cap F_j(K)$ has dimension $n - 2$ exactly when $i$ and $j$ are neighbours.
2. Let $j \in J(i)$. The angle $\theta_{ij}$ between $u_i$ and $u_j$ lies in $(0, \pi)$, and $v_{ij} = (u_j - \cos\theta_{ij} \, u_i)/\sin\theta_{ij}$ is a unit vector in $u_i^\perp$. For $K \in \mathcal{C}$ the facets of the polytope $\pi_i F_i(K)$ in $u_i^\perp$ are the sets $F(\pi_i F_i(K), v_{ij}) = \pi_i(F_i(K) \cap F_j(K))$, $j \in J(i)$, and the $v_{ij}$ are different. The support number is
$$ h_{\pi_i F_i(K)}(v_{ij}) = \frac{h_K(u_j) - \cos\theta_{ij} \, h_K(u_i)}{\sin\theta_{ij}} . $$ {#eq:alfe-facet-numbers}

3. The polytopes $\pi_i F_i(K)$, $K \in \mathcal{C}$, form the class $\mathcal{C}_i$ of $\pi_i F_i(P_0)$ in the space $u_i^\perp$ of dimension $n - 1$. The linear map $L_i : \mathbb{R}^m \to \mathbb{R}^{J(i)}$ with $(L_i x)_j = (x_j - \cos\theta_{ij} \, x_i)/\sin\theta_{ij}$ maps $h(K)$ to the vector of facet numbers of $\pi_i F_i(K)$.
:::

::: proof
Fix $K \in \mathcal{C}$, write $F_i = F_i(K)$ and $h_i = h_K(u_i)$.

1. We show: $F_i \cap F_j$ has dimension $n - 2$ if and only if some vertex $v$ has $i, j \in I(v)$. If the dimension is $n - 2$, the set is a nonempty face by @prop:pltp-faces, part 5, and it contains a vertex of $K$ by part 4. Conversely let $v$ be a vertex with $i, j \in I(v)$. The $u_k$ with $k \in I(v)$ form a basis, so there is a $d$ with $\langle u_i, d \rangle = \langle u_j, d \rangle = 0$ and $\langle u_k, d \rangle = -1$ for the other $k \in I(v)$. For small $s > 0$ the point $x = v + sd$ lies in $K$ and $I(x) = \{i, j\}$. All other rows hold strictly near $x$, so $F_i \cap F_j$ contains a neighbourhood of $x$ in the affine space $\{ y : \langle u_i, y \rangle = h_i, \ \langle u_j, y \rangle = h_j \}$ of dimension $n - 2$, and it lies in this space. Now the sets $I(v)$ do not depend on $K$. Indeed, by @prop:pltp-fan, parts 1 and 3, the cones of dimension $n$ of the fan are the cones $N(K, v) = \operatorname{pos}\{ u_k : k \in I(v) \}$, and $u_l$ lies in such a cone exactly when $l \in I(v)$, since $u_l \in N(K, v)$ means $v \in F(K, u_l) = F_l(K)$. All members of $\mathcal{C}$ have the same fan, so they have the same sets $I(v)$, and part 1 follows.
2. If $u_j = -u_i$, a point $x \in F_i \cap F_j$ gives $h_i = -h_j$, and $K$ lies in the hyperplane $\langle u_i, y \rangle = h_i$, which is false. So $\theta_{ij} \in (0, \pi)$, and $|u_j - \cos\theta_{ij} \, u_i|^2 = \sin^2\theta_{ij}$. On the hyperplane $\langle u_i, x \rangle = h_i$ the map $\pi_i$ is the translation $x \mapsto x - h_i u_i$. For $y \in u_i^\perp$ and $x = y + h_i u_i$ we have $\langle u_k, x \rangle = \langle \pi_i u_k, y \rangle + h_i \cos\theta_{ik}$, where $\cos\theta_{ik} = \langle u_i, u_k \rangle$ for every $k \ne i$, so
$$ \pi_i F_i = \{ y \in u_i^\perp : \langle \pi_i u_k, y \rangle \le h_k - h_i \cos\theta_{ik} \text{ for all } k \ne i \} . $$
For $j \in J(i)$, $\pi_i u_j = \sin\theta_{ij} \, v_{ij}$, so row $j$ says that $\langle v_{ij}, y \rangle$ is at most the right side of @eq:alfe-facet-numbers, with equality exactly on $\pi_i(F_i \cap F_j)$. This set is not empty, so it is $F(\pi_i F_i, v_{ij})$, and @eq:alfe-facet-numbers holds. By part 1 it has dimension $n - 2$, so it is a facet. Conversely let $G$ be a facet of $\pi_i F_i$. Then $G' = G + h_i u_i$ is a facet of $F_i$, so a face of $K$ of dimension $n - 2$ (@prop:pltp-faces, part 5). By @prop:pltp-ridge it lies in exactly one facet $F_j$ with $j \ne i$. The face $F_i \cap F_j$ contains $G'$, and it has dimension at most $n - 2$ by @prop:pltp-faces, part 2, since rows $i$ and $j$ are active on it. So $j \in J(i)$. If $G' = F(F_i, w)$, then also $G' = F(F_i \cap F_j, w)$, a face of the same dimension, so $G' = F_i \cap F_j$ by @prop:pltp-faces, part 3. If $v_{ij} = v_{ik}$ for $j \ne k$, then $F_i \cap F_j = F_i \cap F_k$, and this ridge lies in three facets, against @prop:pltp-ridge.

3. Let $v$ be a vertex of $F_i$. It is a vertex of $K$, so $I(v) = \{i\} \cup J'$ with $n - 1$ elements in $J'$, and each $j \in J'$ is a neighbour by part 1. By part 2, $v$ lies in the facets $\pi_i(F_i \cap F_j)$ of $\pi_i F_i$ with $j \in J'$ and in no other facet. So $\pi_i F_i$ is simple, and it has dimension $n - 1$. Now let $w \in u_i^\perp$. Let $g > 0$ be the least value of $h_i - \langle u_i, v \rangle$ over the vertices $v \notin F_i$, and let $R$ be the largest norm of a vertex. If $2sR|w| < g$, each vertex in $F_i$ gives $u_i + sw$ a larger value than each vertex outside $F_i$. So the vertices of $K$ that maximize $u_i + sw$ are the vertices of $F_i$ that maximize $w$. By @prop:pltp-faces, part 4, $F(K, u_i + sw) = F(F_i, w)$, and $F(\pi_i F_i, w) = \pi_i F(F_i, w)$. For $K, K' \in \mathcal{C}$ take $s$ small for both. Then $\dim F(\pi_i F_i(K), w) = \dim F(K, u_i + sw) = \dim F(K', u_i + sw) = \dim F(\pi_i F_i(K'), w)$. So the projected facets are strongly isomorphic in $u_i^\perp$, and they form the class $\mathcal{C}_i$. The statement on $L_i$ is @eq:alfe-facet-numbers.
:::

Let $V_i$ be the form of @prop:alfe-multilinear for the class $\mathcal{C}_i$ in $u_i^\perp$. It is $(n-1)$-linear on $\mathbb{R}^{J(i)}$. For $n = 2$ the set $\pi_i F_i(K)$ is a segment, and $V_i(y)$ is its length, the sum of the two entries of $y$.

::: proposition prop:alfe-facet-formula (The facet formula for a class) {lean="none: Mathlib has no mixed volumes"}
Let $n \ge 2$, and let $\mathcal{C}$ be a class. For all $x_1, \dots, x_n \in \mathbb{R}^m$,
$$ n V(x_1, \dots, x_n) = \sum_{i=1}^m (x_n)_i \, V_i(L_i x_1, \dots, L_i x_{n-1}) . $$ {#eq:alfe-facet-formula}
:::

::: proof
Let $x_j = h(K_j)$ with $K_j \in \mathcal{C}$. The sum $K_1 + \dots + K_{n-1}$ lies in $\mathcal{C}$, so its facet normals are $u_1, \dots, u_m$, and $F(K_j, u_i) = F_i(K_j)$. In @eq:mixv-facet-formula the number $v(F_i(K_1), \dots, F_i(K_{n-1}))$ is the mixed volume in $u_i^\perp$ of the translates $\pi_i F_i(K_j)$. By @lem:alfe-facets, part 3, it equals $V_i(L_i x_1, \dots, L_i x_{n-1})$. So @eq:alfe-facet-formula holds on $H^n$. Both sides are $n$-linear, so they agree on $(\mathbb{R}^m)^n$ by @lem:alfe-strong-space.
:::

For a polygon class, @eq:alfe-facet-formula gives $2V(x, y) = x^{\mathsf T} M y$ with
$$ M_{ij} = \frac{1}{\sin\theta_{ij}} \ \text{ for } j \in J(i) , \qquad M_{ii} = -\sum_{j \in J(i)} \cot\theta_{ij} , $$ {#eq:alfe-polygon-matrix}
and $M_{ij} = 0$ for the other pairs. For the rectangles $\theta_{ij} = \pi/2$, and we get the matrix of the cycle again. For the regular pentagon with $h_i = 1$, all $\theta_{ij} = 2\pi/5$. The program of @sec:alfe-proof finds the eigenvalues $2\tan(\pi/5) \approx 1.4531$, $0$, $0$ and $-2.3511$ twice.

::: check chk:alfe-fan

1. For the class of $[0, 1]^2$, which vectors $h \in \mathbb{R}^4$ lie in $H$? Write $h = (1, 0, 0, 0)$ as a difference of two vectors of $H$.
2. For the class of the cube $[0, 1]^3$, list the neighbours of the facet with normal $e_1$ and compute $L_1 h$ for $h = h([0, 2]^3)$.
3. Why is the triangle with vertices $0$, $e_1$, $e_2$ in a class, and what are its neighbours?
:::
