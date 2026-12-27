---
title: Cohomology
---

This section puts the cochains of Section 9.1 on the singular chains of a space. Each tool of Chapters 6 and 7 gets a dual form through $\operatorname{Hom}(\cdot, G)$.

## Cochain complexes

::: definition def:coh-cochain (Cochain complex)
A **cochain complex of abelian groups** $C$ is a family of abelian groups $C^n$, one for each $n \in \mathbb{Z}$, with homomorphisms $\delta^n \colon C^n \to C^{n+1}$ such that $\delta^{n+1} \circ \delta^n = 0$ for each $n$. The elements of $Z^n(C) = \ker \delta^n$ are the $n$-cocycles, and the elements of $B^n(C) = \operatorname{im} \delta^{n-1}$ are the $n$-coboundaries. The **cohomology group** of degree $n$ is the quotient
$$ H^n(C) = Z^n(C) / B^n(C) . $$ {#eq:coh-cohomology}
:::

::: lean def:coh-cochain
:::

This is a chain complex (@def:shom-chain-complex) with the degrees raised, so the algebra of Chapters 6 and 7 holds. A *cochain map* $f \colon C \to C'$ is a family of maps $f^n \colon C^n \to C'^n$ with $\delta f = f \delta$, and it induces maps $f^* \colon H^n(C) \to H^n(C')$. A *cochain homotopy* between two cochain maps $f$ and $g$ is a family of maps $s \colon C^n \to C'^{n-1}$ with $\delta s + s \delta = f - g$. As for chains (@prop:shom-chain-homotopy), homotopic cochain maps induce the same maps on cohomology. A short exact sequence $0 \to A \to B \to C \to 0$ of cochain complexes gives a long exact sequence
$$ \cdots \to H^n(A) \to H^n(B) \to H^n(C) \xrightarrow{\delta} H^{n+1}(A) \to H^{n+1}(B) \to \cdots $$ {#eq:coh-long-exact}
by @thm:exc-long-exact, and it is natural. The connecting map sends the class of a cocycle $c \in C^n$ to the class of the element of $A^{n+1}$ that maps to $\delta b$, where $b \in B^n$ maps to $c$.

The main source of cochain complexes is the dual of a chain complex. Let $C$ be a chain complex and $G$ an abelian group. Put
$$ \operatorname{Hom}(C, G)^n = \operatorname{Hom}(C_n, G) , \qquad \delta \varphi = \varphi \circ \partial_{n+1} . $$ {#eq:coh-dual}
Then $\delta \delta \varphi = \varphi \circ \partial \circ \partial = 0$, so this is a cochain complex. We write $H^n(C; G)$ for its cohomology. A chain map $f \colon C \to C'$ gives a cochain map $f^\sharp \colon \operatorname{Hom}(C', G) \to \operatorname{Hom}(C, G)$ with $f^\sharp \varphi = \varphi \circ f$.

::: lemma lem:coh-dual (Duals of chain maps and sequences) {lean="none: this library has not stated it yet"}
Let $G$ be an abelian group.

1. If $s$ is a chain homotopy between chain maps $f, g \colon C \to C'$, then $s^\sharp$, with $s^\sharp \varphi = \varphi \circ s$, is a cochain homotopy between $f^\sharp$ and $g^\sharp$. So a chain homotopy equivalence $f$ induces isomorphisms $f^* \colon H^n(C'; G) \to H^n(C; G)$.
2. Let $0 \to A \xrightarrow{i} B \xrightarrow{j} C \to 0$ be a short exact sequence of chain complexes, and let each $C_n$ be free. Then $0 \to \operatorname{Hom}(C, G) \xrightarrow{j^\sharp} \operatorname{Hom}(B, G) \xrightarrow{i^\sharp} \operatorname{Hom}(A, G) \to 0$ is a short exact sequence of cochain complexes.
:::

::: proof
1. From $\partial s + s \partial = f - g$ we get, for $\varphi \in \operatorname{Hom}(C'_n, G)$,
$$ (\delta s^\sharp + s^\sharp \delta) \varphi = \varphi \circ s \circ \partial + \varphi \circ \partial \circ s = \varphi \circ (f - g) = f^\sharp \varphi - g^\sharp \varphi . $$
If $g f$ and $f g$ are homotopic to identities, then $f^\sharp g^\sharp$ and $g^\sharp f^\sharp$ are cochain homotopic to identities. So $f^*$ and $g^*$ are inverse isomorphisms.
2. Since $C_n$ is free, the sequence $0 \to A_n \to B_n \to C_n \to 0$ splits (@prop:modh-free-splits). So $B_n \cong A_n \oplus C_n$, with $i$ and $j$ the inclusion and the projection. Under $\operatorname{Hom}(A_n \oplus C_n, G) \cong \operatorname{Hom}(A_n, G) \oplus \operatorname{Hom}(C_n, G)$, the maps $j^\sharp$ and $i^\sharp$ are the inclusion and the projection, so the dual sequence is exact. The maps $j^\sharp$ and $i^\sharp$ commute with $\delta$, since $i$ and $j$ commute with $\partial$.
:::

## Singular cohomology

::: definition def:coh-cohomology (Singular cohomology) {lean="none: Mathlib has singular homology, but not singular cohomology"}
Let $X$ be a space, $A \subseteq X$ a subspace and $G$ an abelian group. The group of singular $n$-cochains is $C^n(X; G) = \operatorname{Hom}(C_n(X), G)$, the group of functions from the singular $n$-simplices of $X$ to $G$. The **singular cohomology** of $X$ with coefficients in $G$ is
$$ H^n(X; G) = H^n(\operatorname{Hom}(C_\bullet(X), G)) . $$
With $C^n(X, A; G) = \operatorname{Hom}(C_n(X, A), G)$ the relative group is $H^n(X, A; G)$. We write $H^n(X) = H^n(X; \mathbb{Z})$.
:::

A cochain of $C^n(X, A; G)$ is a cochain on $X$ that vanishes on the simplices of $A$, since $C_n(X, A)$ is free on the simplices of $X$ that do not lie in $A$. A map $f \colon X \to Y$ gives the cochain map $f^\sharp \varphi = \varphi \circ f_\sharp$ and the maps $f^* \colon H^n(Y; G) \to H^n(X; G)$. Here $(g f)^* = f^* g^*$. In degree $0$ a cochain is a function from the points of $X$ to $G$, and $H^0(X; G)$ is the group of functions from the set of path components of $X$ to $G$ (@exr:coh-h0).

::: theorem thm:coh-cohomology-axioms (Properties of singular cohomology) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $G$ be an abelian group.

1. *Homotopy.* If $f, g \colon X \to Y$ are homotopic, then $f^* = g^* \colon H^n(Y; G) \to H^n(X; G)$.
2. *Pairs.* For $A \subseteq X$ with the inclusions $i \colon A \to X$ and $j \colon (X, \emptyset) \to (X, A)$, there is a long exact sequence, natural in maps of pairs,
$$ \cdots \to H^n(X, A; G) \xrightarrow{j^*} H^n(X; G) \xrightarrow{i^*} H^n(A; G) \xrightarrow{\delta} H^{n+1}(X, A; G) \to \cdots . $$
3. *Excision.* If $Z \subseteq A \subseteq X$ and the closure of $Z$ lies in the interior of $A$, then the inclusion induces isomorphisms $H^n(X, A; G) \to H^n(X \setminus Z, A \setminus Z; G)$.
4. *Mayer-Vietoris.* If $A, B \subseteq X$ and their interiors cover $X$, there is a long exact sequence
$$ \cdots \to H^n(X; G) \to H^n(A; G) \oplus H^n(B; G) \to H^n(A \cap B; G) \xrightarrow{\delta} H^{n+1}(X; G) \to \cdots . $$
5. *Point.* For a one point space $P$, $H^0(P; G) \cong G$ and $H^n(P; G) = 0$ for $n \ne 0$.
:::

::: proof
1. A homotopy from $f$ to $g$ gives a chain homotopy $P$ from $f_\sharp$ to $g_\sharp$ by @prop:shom-prism. By part 1 of @lem:coh-dual, $f^\sharp$ and $g^\sharp$ are cochain homotopic, so $f^* = g^*$.
2. The sequence $0 \to C_\bullet(A) \to C_\bullet(X) \to C_\bullet(X, A) \to 0$ is exact, and $C_n(X, A)$ is free. By part 2 of @lem:coh-dual its dual is a short exact sequence of cochain complexes. Its long exact sequence @eq:coh-long-exact is the sequence of the pair. Naturality comes from the naturality in @thm:exc-long-exact.
3. Let $B = X \setminus Z$ and $\mathcal{U} = \{ A, B \}$. The interiors of $A$ and $B$ cover $X$. Let $C^{\mathcal{U}}_\bullet(X)$ be the chains that are sums of simplices in $A$ or in $B$. The maps of @prop:exc-small-chains send the chains of $A$ into chains of $A$, so they pass to the quotients by the chains of $A$. Thus $\iota \colon C^{\mathcal{U}}_\bullet(X) / C_\bullet(A) \to C_\bullet(X, A)$ is a chain homotopy equivalence. Also $C^{\mathcal{U}}_n(X) / C_n(A) \cong C_n(B) / C_n(A \cap B)$, since both are free on the simplices of $B$ that do not lie in $A$. This isomorphism commutes with $\partial$. So the inclusion $C_\bullet(B, A \cap B) \to C_\bullet(X, A)$ is a chain homotopy equivalence. By part 1 of @lem:coh-dual it induces isomorphisms on $H^n(\cdot; G)$.
4. The sequence $0 \to C_\bullet(A \cap B) \to C_\bullet(A) \oplus C_\bullet(B) \to C^{\mathcal{U}}_\bullet(X) \to 0$ of the proof of @thm:exc-mayer-vietoris is exact, with $x \mapsto (x, -x)$ and $(y, z) \mapsto y + z$. The group $C^{\mathcal{U}}_n(X)$ is free on the simplices in $A$ or in $B$. By part 2 of @lem:coh-dual the dual sequence is exact, and @eq:coh-long-exact gives a long exact sequence. Its first terms are $H^n(\operatorname{Hom}(C^{\mathcal{U}}_\bullet(X), G))$. The inclusion $\iota$ is a chain homotopy equivalence by @prop:exc-small-chains, so part 1 of @lem:coh-dual identifies these groups with $H^n(X; G)$.
5. In the proof of @thm:shom-point, $C_n(P) = \mathbb{Z} \sigma_n$, and $\partial \sigma_n$ is $\sigma_{n-1}$ for even $n \ge 2$ and $0$ for odd $n$. With $\operatorname{Hom}(\mathbb{Z} \sigma_n, G) = G$ the dual complex is $G \xrightarrow{0} G \xrightarrow{1} G \xrightarrow{0} G \xrightarrow{1} \cdots$, with cohomology $G$ in degree $0$ and $0$ in the other degrees.
:::

Homotopy equivalences induce isomorphisms on cohomology, and a contractible space has the cohomology of a point. For the spheres, the dual of the induction of @thm:exc-spheres gives
$$ H^n(S^k; G) \cong G \quad \text{for } n = 0, k , \qquad H^n(S^k; G) = 0 \quad \text{otherwise} , $$ {#eq:coh-spheres}
for $k \ge 1$.

## Simplicial and cellular cohomology

For a Delta complex $X$, the simplicial chains $C^\Delta_\bullet(X)$ are free on the simplices of $X$. Their dual gives the simplicial cohomology $H^n_\Delta(X; G)$. For a finite complex, the matrix of $\delta^n$ is the transpose of that of $\partial_{n+1}$ (@alg:coh-coboundary).

For a CW complex $X$, Chapter 8 builds the cellular chain complex $C^{\mathrm{CW}}_\bullet(X)$ (@def:cell-cellular-complex). It is free on the $n$-cells, and its dual gives the cellular cohomology $H^n_{\mathrm{CW}}(X; G)$.

::: proposition prop:coh-cellular (Simplicial and cellular cohomology) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $G$ be an abelian group.

1. For a Delta complex $X$, the map $\theta$ of @thm:shom-simplicial-singular induces isomorphisms $\theta^* \colon H^n(|X|; G) \to H^n_\Delta(X; G)$.
2. For a CW complex $X$, $H^n_{\mathrm{CW}}(X; G) \cong H^n(X; G)$ for each $n$. This isomorphism is not natural as built here, since it comes from a splitting that is not natural.
:::

::: proof
1. The map $\theta \colon C^\Delta_\bullet(X) \to C_\bullet(|X|)$ is a chain map of free chain complexes, and it induces isomorphisms on homology by @thm:shom-simplicial-singular. By @cor:coh-quasi-iso of Section 9.5 it induces isomorphisms on cohomology with coefficients in $G$. That proof uses only algebra.
2. By @thm:cell-cellular-singular, $H_n(C^{\mathrm{CW}}_\bullet(X)) \cong H_n(X)$ for each $n$. Both $C^{\mathrm{CW}}_\bullet(X)$ and $C_\bullet(X)$ are free. By @thm:coh-uct, the cohomology of a free chain complex is determined, up to isomorphism, by its homology groups. So the cohomology groups agree.
:::

## The projective plane

Take the Delta complex of $\mathbb{R}P^2$ with the boundaries @eq:coh-rp2-boundary. Write $v^*, w^*, a^*, \ldots$ for the dual basis: $a^*$ is $1$ on $a$ and $0$ on the other edges. The dual of $\partial \sigma = b - a + c$ and $\partial \tau = a - b + c$ gives
$$ \delta a^* = - \sigma^* + \tau^* , \qquad \delta b^* = \sigma^* - \tau^* , \qquad \delta c^* = \sigma^* + \tau^* , $$ {#eq:coh-rp2-delta}
and $\delta v^* = - a^* - b^*$, $\delta w^* = a^* + b^*$.

* *Degree $0$.* The cocycles are the multiples of $v^* + w^*$, the constant functions. So $H^0(\mathbb{R}P^2) \cong \mathbb{Z}$.
* *Degree $1$.* The cochain $x a^* + y b^* + z c^*$ has coboundary $(-x + y + z) \sigma^* + (x - y + z) \tau^*$. It is a cocycle when $z = x - y$ and $z = y - x$, so when $z = 0$ and $x = y$. The cocycles are the multiples of $a^* + b^* = \delta w^*$, so $H^1(\mathbb{R}P^2) = 0$.
* *Degree $2$.* The coboundaries are spanned by $\tau^* - \sigma^*$ and $\sigma^* + \tau^*$. They contain $2 \sigma^*$, and the matrix with these two rows has determinant $-2$. So $H^2(\mathbb{R}P^2) \cong \mathbb{Z}/2$, generated by the class of $\sigma^*$.

Modulo $2$ all three edges have the coboundary $\sigma^* + \tau^*$, and $\delta v^* = \delta w^* = a^* + b^*$. So $a^* + c^*$ is a cocycle that is not a coboundary, and $H^n(\mathbb{R}P^2; \mathbb{Z}/2) \cong \mathbb{Z}/2$ for $n = 0, 1, 2$.

So the integral groups are $\mathbb{Z}, 0, \mathbb{Z}/2$ (@fig:coh-rp2-cells), while the homology groups are $\mathbb{Z}, \mathbb{Z}/2, 0$ (@prop:shom-rp2). With $\mathbb{Z}/2$ coefficients the groups agree with the homology of @prop:coh-rp2. Section 9.5 explains both facts.

::: figure fig:coh-rp2-cells {fig=g5-coh-rp2-cells width=0.9}
The Delta complex of $\mathbb{R}P^2$, a square with the edges $a$, $b$, $c$ and the triangles $\sigma$ and $\tau$. (a) Integer coefficients: the coboundary of $c^*$ is $\sigma^* + \tau^*$, and the coboundaries of the edges give $2 \sigma^*$, so $\sigma^*$ has order $2$ in $H^2$. (b) Coefficients in $\mathbb{Z}/2$: the cocycle $a^* + c^*$ is not a coboundary, and it generates $H^1$.
:::

::: check chk:coh-cohomology
1. Compute $H^n(S^1)$ from the Delta complex with one vertex and one edge.
2. Let $X$ be a space with two path components. What is $H^0(X; \mathbb{Z}/3)$?
3. In @eq:coh-rp2-delta, is $a^* + c^*$ a cocycle with integer coefficients? Is it a cocycle with coefficients in $\mathbb{Z}/2$?
:::
