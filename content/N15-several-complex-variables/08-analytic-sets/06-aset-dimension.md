---
title: Dimension
---

At a regular point the ring $\mathcal{O}_{n, x}/\mathcal{I}(A_x)$ has the dimension of the submanifold, by @eq:aset-regular-ideal. We take this as the definition at all points.

::: definition def:aset-dimension (Dimension) {lean="none: the algebra is ringKrullDim in Mathlib"}
Let $A$ be an analytic set and $x \in A$. The **dimension of an analytic set** $A$ at $x$ is the [[krull-dimension|Krull dimension]] of a ring:
$$ \dim_x A = \dim \mathcal{O}_{n, x}/\mathcal{I}(A_x) . $$ {#eq:aset-dimension}
We put $\dim A = \sup_{x \in A} \dim_x A$. If $\dim_x A = d$ for all $x \in A$, then $A$ has *pure dimension* $d$. The empty set has the dimension $-\infty$.
:::

::: theorem thm:aset-dimension (Four ways to count) {lean="none: rests on thm:aset-parametrization"}
Let $A$ be an analytic set and $x \in A$. Let $A^1, \dots, A^s$ be the irreducible components of $A_x$, and let $d_i$ be the number $d$ of @thm:aset-parametrization for $A^i$. The regular points of $A$ are dense in $A$, and the following numbers are equal:

1. $\dim_x A$;
2. the largest of the numbers $d_1, \dots, d_s$, that is, of the numbers of free coordinates in the local parametrizations;
3. the largest $d$ such that each neighborhood of $x$ contains regular points of $A$ of dimension $d$;
4. the least $r$ such that there are $f_1, \dots, f_r \in \mathcal{O}_{n, x}$ with $f_i(x) = 0$ whose only common zero on $A$ near $x$ is $x$.
:::

::: proof
Put $\mathfrak{p}_i = \mathcal{I}(A^i)$. For $i \ne j$ we have $A^i \not\subseteq A^j$, so there is $g_{ij} \in \mathfrak{p}_j$ with $g_{ij} \notin \mathfrak{p}_i$. Let $G_i = \prod_{j \ne i} g_{ij}$. Since $\mathfrak{p}_i$ is prime, $G_i \notin \mathfrak{p}_i$. Where $G_i \ne 0$, no other component passes.

*1 and 2.* A prime ideal that contains $\mathcal{I}(A_x) = \bigcap_i \mathfrak{p}_i$ contains one of the $\mathfrak{p}_i$. So each chain of prime ideals over $\mathcal{I}(A_x)$ is a chain over some $\mathfrak{p}_i$. Hence $\dim_x A = \max_i \dim \mathcal{O}_{n, x}/\mathfrak{p}_i = \max_i d_i$.

*Regular points.* We choose representatives of the $A^i$ in a neighborhood $U_0$ of $x$ in which $A = A^1 \cup \dots \cup A^s$ and in which the $g_{ij}$ are holomorphic and vanish on $A^j$. For each $i$ let $P_i$ be a polydisc with $\bar P_i \subseteq U_0$ as in @thm:aset-parametrization, in coordinates that belong to $i$. By @cor:aset-generic for $G_i$ there is a set $S_i \subseteq A^i \cap P_i$, dense in $A^i \cap P_i$, open in $A^i$, and a connected submanifold of dimension $d_i$, on which $G_i \ne 0$. Near a point of $S_i$ the set $A$ is $A^i$. So
$$ S_i \subseteq \operatorname{Reg} A \text{ with dimension } d_i , \qquad S_1 \cup \dots \cup S_s \text{ is dense in } A \text{ near } x . $$ {#eq:aset-good-parts}
In particular the regular points are dense in $A$.

*2 and 3.* Each neighborhood of $x$ contains points of $S_i$, and these are regular points of dimension $d_i$. Conversely let $y$ be a regular point of $A$ in $\bigcap P_i$, of dimension $e$. Near $y$ all points of $A$ are regular of dimension $e$, and some of them are in some $S_i$. So $e = d_i$. Hence near $x$ the dimensions at regular points are exactly the numbers $d_1, \dots, d_s$.

*1 and 4.* Let $R = \mathcal{O}_{n, x}/\mathcal{I}(A_x)$, and let $\mathfrak{m}$ be its maximal ideal. Let $f_1, \dots, f_r$ vanish at $x$. By @thm:aset-nullstellensatz their only common zero on $A$ near $x$ is $x$ exactly if the radical of $\mathcal{I}(A_x) + (f_1, \dots, f_r)$ is $\mathfrak{m}_{n, x}$. This means that the classes of the $f_i$ generate an ideal of $R$ with the radical $\mathfrak{m}$. By @thm:hsam-dimension the least number of generators of such an ideal is $\dim R$.
:::

::: example ex:aset-cone (The cone, counted four times)
Let $A \subseteq \mathbb{C}^3$ be the cone $xy = z^2$, and look at the point $0$. We count its dimension in four ways (@fig:aset-dimension).

1. The polynomial $z^2 - xy$ is irreducible, since $xy$ is no square. So $\mathcal{I}(A_0) = (z^2 - xy)$ by @thm:aset-hypersurface. By @prop:hsam-hypersurface the ring has the dimension $3 - 1 = 2$.
2. The projection to the $(x, y)$-plane has two sheets, $z = \pm\sqrt{xy}$. The discriminant is $4xy$. Two coordinates are free.
3. The derivative $(-y, -x, 2z)$ is not $0$ except at $0$. So all other points are regular, of dimension 2.
4. The functions $x$ and $y$ have only the common zero $0$ on $A$. One function is not enough, by the theorem. For example, $x = 0$ gives $z = 0$, and this is the whole $y$-axis.
:::

::: figure fig:aset-dimension {fig=n15-aset-dimension width=1.0 panels=4}
The four numbers of @ex:aset-cone for the cone $xy = z^2$ at $0$. Panel (a) is a chain of prime ideals in the ring, and (b) shows two sheets over the plane. Panel (c) has a regular point with its tangent plane, and (d) has two equations that leave only $0$.
:::

The dimension can depend on the point, but not in all ways.

::: corollary cor:aset-dimension (How the dimension changes) {lean="none: rests on thm:aset-dimension"}
1. For $y \in A$ near $x$ we have $\dim_y A \le \dim_x A$.
2. Let $A_x$ be irreducible, of dimension $d$. In a neighborhood of $x$ the set $A$ has pure dimension $d$. More generally, near $x$ each component $A^i$ has pure dimension $d_i$.
3. Let $B_x \subseteq A_x$ be germs of analytic sets with $B_x \ne A_x$, and let $A_x$ be irreducible. Then $\dim_x B < \dim_x A$.
4. A germ $A_x$ has $\dim_x A = n$ exactly if $A$ is a neighborhood of $x$. All components of $A_x$ have dimension $n - 1$ exactly if $\mathcal{I}(A_x) = (f)$ for some $f \ne 0$ with $f(x) = 0$.
:::

::: proof
1. Near $x$ the dimensions at regular points are among the numbers $d_1, \dots, d_s$. So the claim follows from part 3 of @thm:aset-dimension at $y$.
2. In the polydisc $P$ of @thm:aset-parametrization each neighborhood of a point $y \in A \cap P$ contains points of $A_\delta$. So the regular points near $y$ have the dimension $d$, and $\dim_y A = d$.
3. The ideal $\mathfrak{p} = \mathcal{I}(A_x)$ is prime, and it is smaller than $\mathcal{I}(B_x)$. We put $\mathfrak{p}$ at the start of a chain of prime ideals over $\mathcal{I}(B_x)$. So $\dim_x A \ge 1 + \dim_x B$.
4. If $\dim_x A = n$, then some $\mathfrak{p}_i$ is $0$ by @lem:aset-coordinates. Now let all $d_i = n - 1$. Then $\mathfrak{p}_i \ne 0$, and it contains an irreducible germ $p_i$. The ideals $(p_i) \subseteq \mathfrak{p}_i$ are both prime with quotients of dimension $n - 1$ (@prop:hsam-hypersurface for $(p_i)$), so they are equal. Hence $\mathcal{I}(A_x) = \bigcap_i (p_i) = (p_1 \cdots p_s)$.

   Conversely let $\mathcal{I}(A_x) = (f)$ with $f \ne 0$ and $f(x) = 0$. The ring $\mathcal{O}_{n, x}$ is factorial (@thm:wprp-noetherian), and the ideal of a germ is equal to its radical. So $f$ is a unit times a product $p_1 \cdots p_s$ of irreducible germs, none of which is a unit times another. Hence $(f) = \bigcap_i (p_i)$, the ideals $(p_i)$ are prime, and none contains another. By @cor:aset-primes and @lem:aset-dictionary the $\mathcal{V}(p_i)$ are the components of $A_x$, and their ideals are the $(p_i)$. By @prop:hsam-hypersurface they have the dimension $n - 1$.
:::

::: example ex:aset-plane-line (A plane and a line)
Let $A \subseteq \mathbb{C}^3$ be given by $zw = 0$ and $zv = 0$, with the coordinates $(z, w, v)$. It is the union of the plane $z = 0$ and the line $w = v = 0$. At the points of the plane the dimension is 2, also at $0$. At the points of the line with $z \ne 0$ it is 1. So $\dim_x A$ is not constant, although $A$ is connected. At $0$ the dimension jumps up, as part 1 allows.
:::

## Cutting with equations

::: corollary cor:aset-cut (Each equation costs at most one dimension) {lean="none: rests on thm:aset-dimension"}
Let $A$ and $B$ be analytic sets in $\Omega$ and $x \in A$.

1. Let $A_x$ be irreducible of dimension $d$, and let $f \in \mathcal{O}_{n, x}$ with $f(x) = 0$ and $f \notin \mathcal{I}(A_x)$. Then each irreducible component of $A_x \cap \mathcal{V}(f)$ has dimension $d - 1$.
2. Let $f_1, \dots, f_r \in \mathcal{O}_{n, x}$ with $f_i(x) = 0$. Then $\dim_x(A \cap \{f_1 = \dots = f_r = 0\}) \ge \dim_x A - r$.
3. If $x \in A \cap B$, then $\dim_x(A \cap B) \ge \dim_x A + \dim_x B - n$.
:::

::: proof
1. Let $R = \mathcal{O}_{n, x}/\mathcal{I}(A_x)$. It has no zero divisors, and the class of $f$ is not $0$. So $\dim R/(f) = d - 1$ by @prop:hsam-hypersurface. By @thm:aset-nullstellensatz the ideal of $C_x = A_x \cap \mathcal{V}(f)$ is the radical of $\mathcal{I}(A_x) + (f)$, and it has the same prime ideals above it. So $\dim_x C = d - 1$, and each component has at most this dimension. Let $C^1$ be a component of $C_x$, of dimension $e$. By @eq:aset-good-parts there are regular points $y$ of $C$ near $x$, of dimension $e$, at which $C = C^1$. We choose $y$ so near that $A$ has pure dimension $d$ near $y$. Let $A'$ be an irreducible component of the germ $A_y$. It has the dimension $d$ by @cor:aset-dimension. If $f$ vanishes on $A'$, then $A' \subseteq C_y$ and $d \le e$, but $e \le d - 1$. So $f \notin \mathcal{I}(A')$. As before, $A' \cap \mathcal{V}(f)$ has the dimension $d - 1$, and it is a part of $C_y$. Hence $d - 1 \le e$.
2. For $r = 1$ let $R$ be as in the proof of part 1, for any germ $A_x$. By @prop:hsam-hypersurface $\dim R/(f_1) \ge \dim R - 1$. For $r > 1$ we repeat this.
3. The set $A \times B \subseteq \Omega \times \Omega$ is analytic. Near $(x, x)$ it contains the points $(y, y')$ with regular points $y$ and $y'$ of the largest dimensions. At them $A \times B$ is a submanifold of dimension $\dim_x A + \dim_x B$. So $\dim_{(x, x)}(A \times B) \ge \dim_x A + \dim_x B$. We cut with the $n$ equations $z_j - w_j = 0$ of the diagonal and use part 2. The linear map $z \mapsto (z, z)$ takes $A \cap B$ to $(A \times B) \cap \{z = w\}$, so the dimensions agree.
:::

Part 3 is false inside a singular set. In $\mathbb{C}^4$ let $Q$ be the cone $xy = zw$, of dimension 3. It contains the planes $x = z = 0$ and $y = w = 0$. They meet only in $0$, but $2 + 2 - 3 = 1$. Two planes in $\mathbb{C}^3$ through $0$ always have a common line. The proof used that $n$ equations describe the diagonal of $\mathbb{C}^n$. The diagonal of $Q$ needs more.

Part 2 gives a test for the number of equations. A curve in $\mathbb{C}^n$ through $x$ has at least $n - 1$ equations near $x$. A set of dimension $n - 2$ is never the zero set of one function.

::: check chk:aset-dimension
1. Let $A = \{(z, w, v) : zw = 0\}$ and $B = \{(z, w, v) : z = w\}$. Find $A \cap B$ and all dimensions at $0$. Compare with part 3 of @cor:aset-cut.
2. Can the zero set of two functions near $0$ in $\mathbb{C}^4$ be a curve? Can that of three functions be a plane?
:::
