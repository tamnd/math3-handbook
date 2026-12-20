---
title: The double centralizer theorem
---

A3 defines the [[centralizer|centralizer]] of an element in a group, for the class equation (@thm:act-class-equation). The same idea for subalgebras measures how a subalgebra sits inside a central simple algebra.

## Centralizers

::: definition def:csa-centralizer (Centralizer of a subalgebra)
Let $B$ be a subalgebra of an algebra $A$. The **centralizer of a subalgebra** $B$ in $A$ is
$$ C_A(B) = \{ x \in A : xb = bx \text{ for all } b \in B \} . $$
:::

The set $C_A(B)$ is a subalgebra of $A$. Also $C_A(A)$ is the center of $A$, $C_A(k) = A$, and $B \subseteq B'$ gives $C_A(B') \subseteq C_A(B)$. Each subalgebra lies in the centralizer of its centralizer: $B \subseteq C_A(C_A(B))$. If $B$ is commutative, then $B \subseteq C_A(B)$.

**The complex numbers in the quaternions.** Let $\mathbb{C} = \mathbb{R} + \mathbb{R}i$ in $\mathbb{H}$. The proof of @prop:csa-quaternion-simple gives $ix - xi = 2x_2\, ij - 2x_3\, j$ for $a = -1$. So $x$ commutes with $i$ exactly when $x_2 = x_3 = 0$, and $C_{\mathbb{H}}(\mathbb{C}) = \mathbb{C}$. Here $\dim \mathbb{C} \cdot \dim C_{\mathbb{H}}(\mathbb{C}) = 2 \cdot 2 = \dim \mathbb{H}$.

**The complex numbers in $M_2(\mathbb{R})$.** The matrices $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ form a subfield $K \cong \mathbb{C}$ of $M_2(\mathbb{R})$. A matrix $\begin{bmatrix} p & q \\ r & s \end{bmatrix}$ commutes with $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ exactly when $s = p$ and $q = -r$. So $C(K) = K$, and again $2 \cdot 2 = 4$.

**Diagonal matrices in $M_2(\mathbb{C})$.** A complex matrix commutes with $\operatorname{diag}(\mathrm{i}, -\mathrm{i})$ exactly when it is diagonal, where $\mathrm{i}$ is the complex number. So the centralizer of the diagonal algebra $\mathbb{C} \times \mathbb{C}$ in $M_2(\mathbb{C})$ is itself, of dimension $2$ over $\mathbb{C}$. @sec:csa-splitting shows that this is the case $\mathbb{C} \subseteq \mathbb{H}$ above after the tensor product with $\mathbb{C}$.

**A subalgebra that is not simple.** Let $T$ be the algebra of upper triangular matrices in $M_2(k)$. A matrix that commutes with $E_{11}$ is diagonal, and a diagonal matrix that commutes with $E_{12}$ is scalar. So $C(T) = k$, and $\dim T \cdot \dim C(T) = 3 \neq 4$. Also $C(C(T)) = M_2(k) \neq T$. The algebra $T$ is not simple, since its strictly upper triangular matrices form an ideal.

## The theorem

::: lemma lem:csa-centralizer-tensor (Centralizers in a tensor product)
Let $B$ be a subalgebra of $A$, and let $E$ be an algebra. In $A \otimes E$,
$$ C_{A \otimes E}(B \otimes 1) = C_A(B) \otimes E . $$
:::

::: proof
The right side lies in the left side. Let $z = \sum_t a_t \otimes e_t$ commute with $B \otimes 1$, with the $e_t$ linearly independent. For $b \in B$, $0 = \sum_t (ba_t - a_tb) \otimes e_t$, so each $ba_t = a_tb$ by @thm:tnsm-free. So each $a_t \in C_A(B)$.
:::

::: theorem thm:csa-double-centralizer (The double centralizer theorem)
Let $A$ be central simple over $k$, let $B$ be a simple subalgebra of $A$, and let $C = C_A(B)$.

1. $C$ is simple, and $\dim_k B \cdot \dim_k C = \dim_k A$.
2. $C_A(C) = B$, and the center of $C$ is the center of $B$.
3. If $B$ is central simple, then $C$ is central simple, and $b \otimes c \mapsto bc$ is an isomorphism $B \otimes C \cong A$.
:::

We call it the **double centralizer theorem**. @fig:csa-centralizer shows it for a subfield.

::: proof
Let $m = \dim B$ and $E = \operatorname{End}_k(B) \cong M_m(k)$. The algebra $A \otimes E$ is central simple by @thm:csa-tensor. For $b \in B$, let $\lambda_b \in E$ be the map $x \mapsto bx$. The maps $f(b) = b \otimes 1$ and $g(b) = 1 \otimes \lambda_b$ are homomorphisms $B \to A \otimes E$. By @thm:csa-skolem-noether, $g(b) = uf(b)u^{-1}$ for a unit $u$. Conjugation by $u$ then maps the centralizer of $f(B)$ onto the centralizer of $g(B)$.

The centralizer of $f(B)$ is $C \otimes E$ by @lem:csa-centralizer-tensor. A map $\varphi \in E$ commutes with each $\lambda_b$ exactly when $\varphi(bx) = b\varphi(x)$, that is, when $\varphi(x) = x\varphi(1)$. So $C_E(\lambda_B)$ is the set of maps $x \mapsto xc$ with $c \in B$, an algebra isomorphic to $B^{\mathrm{op}}$. By @lem:csa-centralizer-tensor with the factors swapped, the centralizer of $g(B)$ is $A \otimes C_E(\lambda_B)$. So
$$ C \otimes E \cong A \otimes B^{\mathrm{op}} . $$
Comparing dimensions gives $\dim C \cdot m^2 = \dim A \cdot m$, which is part 1 for the dimensions. The right side is simple by @thm:csa-tensor. An ideal $I$ of $C$ gives the ideal $I \otimes E$ of $C \otimes E$, so $C$ is simple.

For part 2, $B \subseteq C_A(C)$. Part 1 for the simple subalgebra $C$ gives $\dim C \cdot \dim C_A(C) = \dim A$. So $\dim C_A(C) = \dim B$, and $C_A(C) = B$. The center of $C$ is $C \cap C_A(C) = C \cap B$, and the center of $B$ is $B \cap C_A(B) = B \cap C$.

For part 3, the center of $C$ is now $k$. By @lem:csa-commuting, $b \otimes c \mapsto bc$ is a homomorphism $B \otimes C \to A$. Its domain is simple by @thm:csa-tensor, so it is injective. By part 1 both sides have dimension $\dim A$.
:::

For $B = \mathbb{C}$ in $\mathbb{H}$ the theorem gives $C = \mathbb{C}$, as computed above. For $B = M_2(k)$ embedded in $M_4(k) \cong M_2(k) \otimes M_2(k)$ as $M_2(k) \otimes 1$, part 3 gives $C = 1 \otimes M_2(k)$.

## Maximal subfields

A subfield of $A$ is a subalgebra that is a field. It contains $k$, since it is a subalgebra.

::: proposition prop:csa-maximal-subfield (Maximal subfields)
Let $A$ be central simple over $k$ of degree $n$, and let $K$ be a subfield of $A$. Then $[K : k] \leq n$, with equality exactly when $C_A(K) = K$. If $A = D$ is a division algebra, then $K$ is a maximal subfield of $D$ exactly when $[K : k] = n$.
:::

::: proof
The field $K$ is simple and commutative, so $K \subseteq C_A(K)$. By @thm:csa-double-centralizer, $[K : k] \cdot \dim C_A(K) = n^2$. Since $[K : k] \leq \dim C_A(K)$, we get $[K : k]^2 \leq n^2$, with equality exactly when $K = C_A(K)$.

Let $A = D$, and let $K$ be a maximal subfield. For $x \in C_D(K)$, the ring $K[x]$ is commutative, has no zero divisors, and has finite dimension over $k$. As in the proof of @cor:artw-closed, it is a field. So $K[x] = K$ and $x \in K$. Thus $C_D(K) = K$, and $[K : k] = n$. Conversely, if $[K : k] = n$, then a subfield $L \supseteq K$ has $n \leq [L : k] \leq n$, so $L = K$.
:::

So $k \subset K \subset D$ has dimensions $1$, $n$ and $n^2$ over $k$, as in @fig:csa-centralizer.

::: figure fig:csa-centralizer {fig=a6-csa-centralizer width=0.9}
Left: a maximal subfield $K$ of a central division algebra $D$ of degree $n$, with $C_D(K) = K$ and the dimensions $1$, $n$, $n^2$ over $k$. Right: the case $\mathbb{R} \subset \mathbb{C} \subset \mathbb{H}$, with dimensions $1$, $2$, $4$, and $C_{\mathbb{H}}(\mathbb{C}) = \mathbb{C}$.
:::

**The subfields of the quaternions.** Let $w \in P$ with $N(w) = 1$. Then $w^2 = -1$, so $\mathbb{R} + \mathbb{R}w$ is a subfield isomorphic to $\mathbb{C}$. Each subfield $K \neq \mathbb{R}$ of $\mathbb{H}$ has degree $2$ by @prop:csa-maximal-subfield. It contains some $x = x_0 + v$ with $v \in P$, $v \neq 0$, and then $K = \mathbb{R} + \mathbb{R}w$ with $w = v/\sqrt{N(v)}$. The unit vectors $w$ and $-w$ give the same field. So the subfields of $\mathbb{H}$ isomorphic to $\mathbb{C}$ match the lines through $0$ in $P = \mathbb{R}^3$ (@fig:csa-maximal-subfields). By @prop:csa-rotations, the rotation that maps one line to another is a conjugation, so all these subfields are conjugate in $\mathbb{H}$.

::: figure fig:csa-maximal-subfields {fig=a6-csa-maximal-subfields width=0.7}
The maximal subfields of $\mathbb{H}$. Each pair $\pm w$ of opposite points on the unit sphere of the pure quaternions gives the subfield $\mathbb{R} + \mathbb{R}w \cong \mathbb{C}$. The three drawn lines are the subfields through $i$, through $j$, and through $\frac{1}{\sqrt 3}(i + j + ij)$.
:::

::: check chk:csa-centralizer
1. Find the centralizer of the algebra of diagonal matrices in $M_3(\mathbb{Q})$. Is this algebra simple?
2. A central division algebra has dimension $9$ over $k$. What degree does a maximal subfield have?
3. Find the centralizer of $j$ in $\mathbb{H}$.
:::
