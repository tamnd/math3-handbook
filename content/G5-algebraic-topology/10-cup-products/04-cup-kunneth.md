---
title: The Künneth formula
---

This section finds the ring of a product $X \times Y$ from the rings of $X$ and $Y$. The tool is the cross product, a cup product of classes pulled back from the two factors. When the cohomology of $Y$ is free, the cross product gives an isomorphism of rings. The main application is the ring of the torus $T^n$.

## The cross product

Let $p_1 \colon X \times Y \to X$ and $p_2 \colon X \times Y \to Y$ be the projections.

::: definition def:cup-cross (Cross product) {lean="none: the definition uses singular cohomology, which Mathlib does not have"}
For $a \in H^p(X; R)$ and $b \in H^q(Y; R)$, the **cross product in cohomology** is
$$ a \times b = p_1^* a \smile p_2^* b \in H^{p+q}(X \times Y; R) . $$
:::

The cross product is bilinear over $R$, so it gives a homomorphism of $R$-modules
$$ \mu \colon H^*(X; R) \otimes_R H^*(Y; R) \to H^*(X \times Y; R) , \qquad a \otimes b \mapsto a \times b . $$ {#eq:cup-cross}
The tensor product of two graded commutative rings $A$ and $B$ is a graded ring, with $(A \otimes B)^n = \bigoplus_{p+q=n} A^p \otimes B^q$ and the product
$$ (a \otimes b)(c \otimes d) = (-1)^{|b| |c|} \, a c \otimes b d . $$
The sign is the one that @thm:cup-commutative attaches to moving $b$ past $c$.

::: proposition prop:cup-cross-ring (The cross product is a ring map) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
The map $\mu$ of @eq:cup-cross is a homomorphism of graded rings. For classes $a$, $c$ of $X$ and $b$, $d$ of $Y$, $(a \times b) \smile (c \times d) = (-1)^{|b| |c|} (a \smile c) \times (b \smile d)$.
:::

::: proof
By associativity and @thm:cup-commutative,
$$ p_1^* a \, p_2^* b \, p_1^* c \, p_2^* d = (-1)^{|b| |c|} \, p_1^* a \, p_1^* c \, p_2^* b \, p_2^* d , $$
and naturality turns the right side into $(-1)^{|b| |c|} p_1^*(a c) \, p_2^*(b d)$. The unit goes to $1 \times 1 = 1$.
:::

## The formula

::: theorem thm:cup-kunneth (The Künneth formula) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $X$ and $Y$ be finite CW complexes, and let $R$ be a commutative ring such that each $H^k(Y; R)$ is a free $R$-module of finite rank. Then the cross product @eq:cup-cross is an isomorphism of graded rings
$$ H^*(X; R) \otimes_R H^*(Y; R) \cong H^*(X \times Y; R) . $$ {#eq:cup-kunneth}
:::

The name **Künneth formula** covers this theorem and its forms over $\mathbb{Z}$ with a torsion term. The hypothesis on $Y$ holds when $R$ is a field, and over $\mathbb{Z}$ when the homology of $Y$ is free, by @prop:coh-free-case. The proof splits the cochains of $Y$ into the cohomology and pieces with no cohomology. That needs a lemma on cochain complexes of $R$-modules, whose tensor product is $(A \otimes_R B)^n = \bigoplus_{p+q=n} A^p \otimes_R B^q$ with
$$ \delta (a \otimes b) = \delta a \otimes b + (-1)^{|a|} \, a \otimes \delta b . $$ {#eq:cup-tensor-delta}

::: lemma lem:cup-split (Splitting off the cohomology) {lean="none: this library has not stated it yet"}
Let $A$ and $B$ be cochain complexes of finitely generated free $R$-modules, with $B^k = 0$ for $k < 0$ and $k > N$. If each $H^k(B)$ is free, then $[a] \otimes [b] \mapsto [a \otimes b]$ is an isomorphism $H(A) \otimes_R H(B) \to H(A \otimes_R B)$.
:::

::: proof
Let $Z^k \subseteq B^k$ be the cocycles and $I^k = \delta B^{k-1}$ the coboundaries. Call a module good if it is a direct summand of a finitely generated free module. A map onto a good module has a section, so the sequence splits. We show by descending induction on $k$ that $I^k$ is good. First $I^{N+1} = 0$. If $I^{k+1}$ is good, then $0 \to Z^k \to B^k \xrightarrow{\delta} I^{k+1} \to 0$ splits, so $Z^k$ is good. Since $H^k(B)$ is free, $0 \to I^k \to Z^k \to H^k(B) \to 0$ splits, so $I^k$ is good.

The splittings give $B^k = H'^k \oplus I^k \oplus J^k$, where $H'^k \cong H^k(B)$ lies in $Z^k$, and $\delta$ maps $J^k$ onto $I^{k+1}$ with no kernel. So $B$ is the direct sum of the complex $H'$, with $\delta = 0$, and the complexes $E_k = (J^k \xrightarrow{\delta} I^{k+1})$. Then $A \otimes B$ is the direct sum of $A \otimes H'$ and the $A \otimes E_k$.

Each $A \otimes E_k$ has no cohomology. Write $x'$ for $\delta x \in I^{k+1}$, where $x \in J^k$, and let $h(a \otimes x') = (-1)^{|a|} a \otimes x$ and $h(a \otimes x) = 0$. A check with @eq:cup-tensor-delta gives $\delta h + h \delta = 1$, so each cocycle $z$ is $\delta (h z)$. The module $H'^k$ is free and $\delta = 0$ on it, so $A \otimes H'$ is a direct sum of copies of $A$ with shifted degrees. So $H(A \otimes H') = H(A) \otimes H'$. The inclusion $H' \to B$ induces $H' \cong H(B)$, and the lemma follows.
:::

::: proof (Proof of @thm:cup-kunneth)
The proof has three steps.

1. *Cells.* The product $X \times Y$ is a CW complex with the cells $e \times f$, for the cells $e$ of $X$ and $f$ of $Y$ [@hatcher2002, Theorem A.6]. With suitable orientations its cellular boundary is $d(e \times f) = d e \times f + (-1)^{|e|} e \times d f$ [@hatcher2002, Section 3.B]. So $e \times f \mapsto e \otimes f$ is an isomorphism of chain complexes $C^{\mathrm{CW}}_\bullet(X \times Y) \cong C^{\mathrm{CW}}_\bullet(X) \otimes C^{\mathrm{CW}}_\bullet(Y)$.
2. *Duals.* The groups are free of finite rank, so the dual of a tensor product is the tensor product of the duals. The dual basis element $(e \times f)^*$ goes to $e^* \otimes f^*$, and the coboundaries match @eq:cup-tensor-delta. This gives $C^\bullet_{\mathrm{CW}}(X \times Y; R) \cong A \otimes_R B$, with $A = C^\bullet_{\mathrm{CW}}(X; R)$ and $B = C^\bullet_{\mathrm{CW}}(Y; R)$.
3. *Cohomology.* By part 2 of @prop:coh-cellular, $H(A) \cong H^*(X; R)$ and $H(B) \cong H^*(Y; R)$, which is free. By @lem:cup-split, $[a] \otimes [b] \mapsto [a \otimes b]$ is an isomorphism $H(A) \otimes_R H(B) \to H^*(X \times Y; R)$.

The isomorphism of part 2 of @prop:coh-cellular is not natural, so the steps give an isomorphism of groups but do not show that it is $\mu$. That $\mu$ itself is bijective is [@hatcher2002, Theorem 3.15]. Its proof treats both sides as cohomology theories in $X$, with $\mu$ a natural map between them, and proceeds by induction on the cells. By @prop:cup-cross-ring, $\mu$ preserves products.
:::

Over $\mathbb{Z}$ with no hypothesis on $Y$, there is an exact sequence, natural in $X$ and $Y$,
$$ 0 \to \bigoplus_{i+j=n} H^i(X) \otimes H^j(Y) \xrightarrow{\mu} H^n(X \times Y) \to \bigoplus_{i+j=n+1} \operatorname{Tor}(H^i(X), H^j(Y)) \to 0 $$ {#eq:cup-kunneth-tor}
for finite CW complexes $X$ and $Y$ [@hatcher2002, Section 3.B]. It splits, but the splitting is not natural. The term with $\operatorname{Tor}$ of @def:coh-tor plays the part it plays in the universal coefficient theorem. For $X = Y = \mathbb{R}P^2$ it gives $H^3(X \times Y) \cong \operatorname{Tor}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$, a class that is not a cross product.

## The torus of dimension n

Let $T^n = S^1 \times \cdots \times S^1$, with the projections $p_i \colon T^n \to S^1$. Let $u \in H^1(S^1)$ be the generator dual to the loop of the circle, and let $\alpha_i = p_i^* u$. For a subset $S = \{ i_1 < \cdots < i_k \}$ of $\{ 1, \ldots, n \}$, write $\alpha_S = \alpha_{i_1} \cdots \alpha_{i_k}$, with $\alpha_\emptyset = 1$.

::: proposition prop:cup-tn (The ring of the torus) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
The classes $\alpha_S$ with $|S| = k$ form a basis of $H^k(T^n)$, and
$$ \alpha_i \alpha_j = - \alpha_j \alpha_i , \qquad \alpha_i^2 = 0 . $$
So $H^*(T^n)$ is the exterior algebra $\Lambda_{\mathbb{Z}}[\alpha_1, \ldots, \alpha_n]$, and $H^k(T^n) \cong \mathbb{Z}^{\binom{n}{k}}$.
:::

::: proof
The relations hold in any graded commutative ring for elements of degree $1$, except $\alpha_i^2 = 0$, which is $p_i^*(u^2) = 0$ since $H^2(S^1) = 0$. For the basis we use induction on $n$; the case $n = 1$ is the circle. Write $T^n = T^{n-1} \times S^1$, and let $q \colon T^n \to T^{n-1}$ be the projection. The ring $H^*(S^1)$ is free with the basis $1$, $u$. By @thm:cup-kunneth, each class of $T^n$ is uniquely $x \times 1 + y \times u$ with $x, y \in H^*(T^{n-1})$. Now $x \times 1 = q^* x$ and $1 \times u = \alpha_n$. The classes $q^* \alpha_S$ are the $\alpha_S$ for $S \subseteq \{ 1, \ldots, n - 1 \}$, since $p_i \circ q$ is the $i$-th projection. So the basis is the $\alpha_S$ and $\alpha_S \alpha_n = \alpha_{S \cup \{ n \}}$, which is all the $\alpha_S$.
:::

For $n = 2$ this is @prop:cup-torus again, with $\alpha_1 \alpha_2$ the generator of $H^2(T^2)$. The ring is the exterior algebra of @def:wedge-exterior-algebra built over $\mathbb{Z}$ in place of a field: the basis $e_S$ of $\Lambda V$ and the signs of part 4 of @prop:wedge-product-rules match the $\alpha_S$. The same proof with coefficients in a ring $R$ gives $H^*(T^n; R) = \Lambda_R[\alpha_1, \ldots, \alpha_n]$.

::: check chk:cup-kunneth
1. Use @thm:cup-kunneth to find $H^*(S^2 \times S^4)$ with its products, and compare it with $H^*(S^6)$.
2. In $H^*(T^3)$, compute $(\alpha_1 + \alpha_2)(\alpha_2 + \alpha_3)(\alpha_1 + \alpha_3)$.
3. Find $H^*(\mathbb{R}P^2 \times \mathbb{R}P^2; \mathbb{Z}/2)$ as a vector space in each degree.
:::
