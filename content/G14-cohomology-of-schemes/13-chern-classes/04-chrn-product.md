---
title: The intersection product
---

## The diagonal

The points of $V \cap W$ are the points of $V \times W$ on the diagonal (@fig:chrn-diagonal). So one Gysin map gives all products.

::: figure fig:chrn-diagonal {fig=g14-chrn-diagonal width=0.8}
Two sets $V$ and $W$ of points on a line $X$. Their common points are the points where $V \times W$ meets the diagonal of $X \times X$.
:::

::: lemma lem:chrn-diagonal (The diagonal of a smooth scheme) {lean="none: left to a later pass"}
Let $X$ be smooth over $K$ of relative dimension $n$, with the diagonal $\delta : X \to X \times X$.

1. $\delta$ is a regular embedding of codimension $n$, and its normal sheaf is the tangent sheaf $\mathcal{T}_X$.
2. Let $f : Y \to X$ be a morphism. The preimage of the diagonal under $f \times 1 : Y \times X \to X \times X$ is the graph of $f$, a copy of $Y$. Its normal cone is the total space of $f^\ast\mathcal{T}_X$.
:::

::: proof
Let $\mathcal{I}$ be the ideal sheaf of the diagonal.

1. By @def:smo-sheaf $\mathcal{I}/\mathcal{I}^2 = \Omega_{X/K}$, and this is locally free of rank $n$ (@prop:smo-locally-free). So by Nakayama $n$ elements generate $\mathcal{I}_z$ for each $z = \delta(x)$. The scheme $X \times X$ is smooth of relative dimension $2n$ (@prop:smo-permanence). So $\mathcal{O}_{X \times X,z}$ is regular (@thm:smo-regular), hence Cohen-Macaulay. Its dimension minus $n$ is the dimension of $\mathcal{O}_{X,x}$, by @prop:mph-dimension. So the $n$ elements are a regular sequence by part 3 of @prop:sdua-cm-rules.

2. The points of $Y \times X$ over the diagonal are the pairs $(y, f(y))$. We regard $X \times X$ as a scheme over $X$ by the first projection. By part 1 and @lem:chrn-regular the sheaves $\mathcal{I}^m/\mathcal{I}^{m+1}$ are locally free on $X$. So the sheaves $\mathcal{O}/\mathcal{I}^m$ are flat over $X$, and the sequences $0 \to \mathcal{I}^m/\mathcal{I}^{m+1} \to \mathcal{O}/\mathcal{I}^{m+1} \to \mathcal{O}/\mathcal{I}^m \to 0$ remain exact after the base change $f$. For the ideal sheaf $\mathcal{I}'$ of the graph this gives $\mathcal{I}'^m/\mathcal{I}'^{m+1} = f^\ast(\mathcal{I}^m/\mathcal{I}^{m+1}) = \operatorname{Sym}^m(f^\ast\Omega_{X/K})$. $\square$
:::

For $\alpha \in A_k(X)$ and $\beta \in A_l(Y)$ there is a class $\alpha \times \beta \in A_{k+l}(X \times Y)$ with $[V] \times [W] = [V \times W]$ for closed subschemes $V$ and $W$ of pure dimension. For a fixed $W$ the map $[V] \mapsto [V \times W]$ is the flat pull-back along $X \times W \to X$, followed by the push-forward to $X \times Y$. So it respects $\sim$, and the same holds for a fixed $V$.

::: definition def:chrn-product (Intersection product) {lean="none: left to a later pass"}
Let $X$ be smooth over $K$ of relative dimension $n$. The **intersection product of cycles** is
$$ A_k(X) \times A_l(X) \to A_{k+l-n}(X) , \qquad \alpha \cdot \beta = \delta^\ast(\alpha \times \beta) . $$ {#eq:chrn-product}
:::

For closed subschemes $V, W$ of pure dimension there is a finer class. The preimage of the diagonal in $V \times W$ is $V \cap W$. So $\delta^![V \times W]$ lies in $A_{k+l-n}(V \cap W)$, and its push-forward to $X$ is $[V] \cdot [W]$ by part 1 of @thm:chrn-gysin. If $V \cap W$ is empty, the product is $0$.

::: theorem thm:chrn-product (Rules for the product) {lean="none: left to a later pass"}
Let $X$ be smooth over $K$ of relative dimension $n$.

1. The product is bilinear and commutative, and $[X]$ is its unit.
2. For a bundle $\mathcal{E}$ on $X$ we have $(c_i(\mathcal{E}) \cap \alpha) \cdot \beta = c_i(\mathcal{E}) \cap (\alpha \cdot \beta)$. In particular $[D] \cdot \beta = c_1(\mathcal{O}_X(D)) \cap \beta$ for an effective Cartier divisor $D$.
:::

::: proof

1. The product is bilinear by its definition. Let $\tau$ exchange the two factors of $X \times X$. Then $\tau^\ast(\alpha \times \beta) = \beta \times \alpha$, and $\tau$ is the identity on the diagonal. So parts 1 and 2 of @thm:chrn-gysin give $\delta^\ast\tau^\ast = \delta^\ast$. For a subvariety $V$ the cone of $V$ in $V \times X$ is $N'$ by part 2 of @lem:chrn-diagonal. So $\delta^![V \times X] = [V]$ by @eq:chrn-gysin, and $[V] \cdot [X] = [V]$.

2. The class $(c_i(\mathcal{E}) \cap \alpha) \times \beta$ is $c_i(\operatorname{pr}_1^\ast\mathcal{E}) \cap (\alpha \times \beta)$, since $c_i$ is compatible with flat pull-back and proper push-forward. So the first claim is part 4 of @thm:chrn-gysin. For $D$ we have $[D] = c_1(\mathcal{O}_X(D)) \cap [X]$, and $[X]$ is the unit. $\square$
:::

On a smooth projective surface the second rule shows that $\deg([C] \cdot [D])$ is the number $C \cdot D$ of @def:rrsf-intersection, by @prop:chgr-agreement.

::: theorem thm:chrn-associative (Associativity) {lean="none: left to a later pass"}
Let $X$ be smooth over $K$ of relative dimension $n$. Then $(\alpha \cdot \beta) \cdot \gamma = \alpha \cdot (\beta \cdot \gamma)$ for all classes on $X$. So $A_\ast(X)$ is a commutative ring.
:::

The proof has two steps. Both sides come from $\alpha \times \beta \times \gamma$ by two Gysin maps, for the diagonal of the first two factors and of the last two. And two Gysin maps commute. The solution of @exr:chrn-associative has the full proof. See also [@stacksproject2026, Tag 0FC1]. No proof in the chapter uses this theorem.

## Bézout in all dimensions

::: corollary cor:chrn-bezout (Bézout's theorem) {lean="none: left to a later pass"}
Let $V$ and $W$ be closed subschemes of $\mathbb{P}^n$ of pure dimensions $k$ and $l$ with $k + l \geq n$. Then $[V] \cdot [W] = \deg V \cdot \deg W \cdot [L_{k+l-n}]$, where $L_m$ is a linear subspace of dimension $m$. If $k + l = n$ and $V \cap W$ is finite, let $m_P$ be the coefficient of $[P]$ in $\delta^![V \times W] \in A_0(V \cap W)$. Then
$$ \sum_{P \in V \cap W}m_P\,[\kappa(P) : K] = \deg V \cdot \deg W . $$ {#eq:chrn-bezout}
:::

::: proof
By @thm:chgr-projective-space $[V] = \deg V \cdot [L_k]$. A linear subspace $L_k$ is cut out of $L_{k+1}$ by one linear form, so $[L_k] = h^{n-k} \cap [\mathbb{P}^n]$ with $h = c_1(\mathcal{O}(1))$. By part 2 of @thm:chrn-product $[L_k] \cdot [L_l] = h^{(n-k)+(n-l)} \cap [\mathbb{P}^n] = [L_{k+l-n}]$. For $k + l = n$ we take degrees. $\square$
:::

## The multiplicity at a point

Let $V$ and $W$ be closed subschemes of pure dimensions $k$ and $l$ in a smooth $X$, with $k + l = n$. Let $P$ be an isolated point of $V \cap W$, and $m_P$ the coefficient of $[P]$ in $\delta^![V \times W]$. 

::: proposition prop:chrn-multiplicity (Bounds for the multiplicity) {lean="none: left to a later pass"}
We have $1 \leq m_P \leq \ell(\mathcal{O}_{V \cap W,P})$. If the local ring of $V \times W$ at $\delta(P)$ is Cohen-Macaulay, then $m_P = \ell(\mathcal{O}_{V \cap W,P})$.
:::

::: proof
By part 1 of @thm:chrn-gysin we may replace $X$ by a neighbourhood of $P$. So let $V \cap W = \operatorname{Spec}A$ with a local ring $A$ of finite length and $\mathcal{T}_X$ free. Then $N' = \mathbb{A}^n_A$ has one component, with the generic point $\eta$ and the reduced structure $\pi'^{-1}(P)$. The cone $C$ of $V \cap W$ in $V \times W$ is a closed subscheme of $N'$. It is not empty, so it has pure dimension $n$ by @thm:chrn-deformation. Hence $\eta \in C$ and $[C] = \ell(\mathcal{O}_{C,\eta})\,\pi'^\ast[P]$. So $m_P = \ell(\mathcal{O}_{C,\eta}) \geq 1$. The ring $\mathcal{O}_{C,\eta}$ is a quotient of $\mathcal{O}_{N',\eta}$. The length of this ring is $\ell(A)$, because $[N'] = \pi'^\ast[\operatorname{Spec}A]$.

By @lem:chrn-diagonal $n$ elements generate the ideal of $V \cap W$ in the local ring of $V \times W$ at $\delta(P)$. This ring has dimension $n$. If it is Cohen-Macaulay, the elements are a regular sequence. Then $C = N'$ by @lem:chrn-regular, and $m_P = \ell(A)$. $\square$
:::

This is so if $V$ and $W$ are smooth at $P$, since then $V \times W$ is regular there. In general the length can be too large.

::: example ex:chrn-planes (Two planes and a third)
In $X = \mathbb{A}^4$ with the coordinates $x, y, z, w$ let $V$ be the union of the planes $V_1 : x = y = 0$ and $V_2 : z = w = 0$. This is the scheme of @fig:sdua-planes with the ideal $(xz, xw, yz, yw)$. Let $W$ be the plane $x = z$, $y = w$ (@fig:chrn-planes). Then $V \cap W$ has the ring $K[x, y]/(x^2, xy, y^2)$ of length $3$.

The product is additive, and $W$ meets each plane $V_j$ in the reduced origin. So $m_P = 1 + 1 = 2$. If we move $W$ to $x = z + a$, $y = w + b$ with $(a, b) \neq (0, 0)$, it meets $V$ in the two points $(0, 0, -a, -b)$ and $(a, b, 0, 0)$. :::

::: figure fig:chrn-planes {fig=g14-chrn-planes width=0.95}
Two planes in $\mathbb{A}^4$, drawn as lines, and a third plane $W$. Left: $W$ goes through the common point, and the length is $3$. Right: after a small move there are two points of length $1$.
:::

Serre found a correction with Tor.

::: theorem thm:chrn-serre (Serre's formula) {lean="none: stated here, not proved"}
Let $V$, $W$ and $P$ be as above. Then
$$ m_P = \sum_{i \geq 0}(-1)^i\,\ell\bigl(\operatorname{Tor}_i^{\mathcal{O}_{X,P}}(\mathcal{O}_{V,P}, \mathcal{O}_{W,P})\bigr) . $$ {#eq:chrn-serre}
:::

We do not prove this theorem. The term for $i = 0$ is the length of $\mathcal{O}_{V \cap W,P}$. Only one step of the proof is missing here. Let $B$ be the local ring of $V \times W$ at $\delta(P)$ and $g_1, \dots, g_n$ generators of the ideal $I$ of the diagonal. By the proof above $m_P$ is the length of $\bigoplus I^m/I^{m+1}$ at $\eta$. So $\ell(I^m/I^{m+1})$ is a polynomial in $m$ for large $m$, with the leading term $m_P\,m^{n-1}/(n-1)!$ if $n \geq 1$. The missing step is this: the number $m_P$ of such a polynomial is the alternating sum of the lengths of the homology of the Koszul complex of $g_1, \dots, g_n$ on $B$. This is Theorem 43.15.5 of [@stacksproject2026, Tag 0AZZ], taken there from [@serre1965]. The Koszul complex on $X \times X$ resolves the diagonal, so this homology is $\operatorname{Tor}_i$ of the diagonal and $V \times W$ over $X \times X$. A tensor product over $K$ of free resolutions of $\mathcal{O}_V$ and $\mathcal{O}_W$ shows that it is also the $\operatorname{Tor}_i$ of the theorem.

In @ex:chrn-planes the lengths are $3, 1, 0$, and $3 - 1 = 2$ (@exr:chrn-tor). The right side makes sense for finitely generated modules $M, N \neq 0$ over every regular local ring $R$ with $M \otimes N$ of finite length. A preprint of September 23, 2026 claims that it is positive if $\dim M + \dim N = \dim R$, and it is not refereed [@openai2026serrepos].

::: check chk:chrn-product

1. Two surfaces of degree $2$ and $3$ in $\mathbb{P}^4$ meet in finitely many points. What is the sum of the multiplicities?
2. Let $X$ be a smooth projective curve and $P, Q$ rational points. What is $[P] \cdot [Q]$, and what is $[X] \cdot [P]$?
3. Let $V$ be three planes through the origin of $\mathbb{A}^4$ of which each two meet only there. Let $W$ be a plane that meets each of them only at the origin, in a reduced point. What is $m_P$?
:::
