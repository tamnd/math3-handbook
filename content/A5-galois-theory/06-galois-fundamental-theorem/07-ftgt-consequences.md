---
title: First consequences
---

The fundamental theorem turns questions about fields into questions about finite groups. This section uses it three times. It proves the fundamental theorem of algebra from Sylow's theorem. It finishes the criterion for constructible numbers that Chapter 3 left open in @sec:rcc-converse. And it computes the Galois group of a field made from two smaller ones.

## The fundamental theorem of algebra

S23 stated that every nonconstant complex polynomial has a complex root (@thm:fta-fundamental). Here is a proof that uses only two facts from analysis, and puts all the rest into the group.

1. A real polynomial of odd degree has a real root. For large $\lvert x\rvert$ its sign is that of its leading term, so it takes both signs, and the intermediate value theorem (N1, @thm:intermediate-value) gives a root.
2. Every complex number has a complex square root: $re^{i\varphi}$ has the square root $\sqrt r\,e^{i\varphi/2}$.

From the first fact, $\mathbb{R}$ has no extension of odd degree $m > 1$. Such an extension $E$ is $\mathbb{R}(\alpha)$ for some $\alpha$, by the primitive element theorem (@thm:sepn-primitive-element). The minimal polynomial of $\alpha$ is irreducible of odd degree $m$. By the first fact it has a real root, so $m = 1$. From the second fact, $\mathbb{C}$ has no extension of degree 2. Such an extension would be $\mathbb{C}(\sqrt d)$ with $d \in \mathbb{C}$, by the remark before @thm:rcc-tower, and $d$ already has a square root in $\mathbb{C}$.

::: theorem thm:ftgt-fta (The fundamental theorem of algebra)
Every nonconstant polynomial $f \in \mathbb{C}[x]$ has a root in $\mathbb{C}$.
:::

::: proof
Let $E$ be a splitting field of $f$ over $\mathbb{C}$. It is enough to show that every finite extension $E$ of $\mathbb{C}$ is $\mathbb{C}$ itself.

By the tower law $E/\mathbb{R}$ is finite, and it is separable since the characteristic is 0. Let $L$ be a normal closure of $E/\mathbb{R}$ (@def:sepn-normal-closure). Then $L/\mathbb{R}$ is Galois, as shown at the end of @sec:ftgt-galois, and $\mathbb{R} \subset \mathbb{C} \subseteq E \subseteq L$. Let $G = \operatorname{Gal}(L/\mathbb{R})$ and write $\lvert G\rvert = 2^km$ with $m$ odd.

By the first Sylow theorem (A3, @thm:syl-first), $G$ has a subgroup $P$ of order $2^k$. By @thm:ftgt-fundamental its fixed field $L^P$ has degree $[G : P] = m$ over $\mathbb{R}$. This degree is odd, so $m = 1$, and $G$ is a 2-group.

Now let $H = \operatorname{Gal}(L/\mathbb{C})$, a subgroup of $G$ of order $2^{k-1}$, since $[\mathbb{C} : \mathbb{R}] = 2$. Suppose $k \geq 2$. By @prop:jh-p-group-series, $H$ has a subgroup $H_1$ of index 2. Its fixed field $L^{H_1}$ has degree $[H : H_1] = 2$ over $\mathbb{C}$, which is impossible. So $k = 1$ and $L = \mathbb{C}$. Since $E \subseteq L$, $E = \mathbb{C}$.
:::

::: lean thm:ftgt-fta
:::

@fig:ftgt-fta draws the two halves of the proof. Analysis appears only in the two facts. Sylow's theorem pushes the odd part of the degree down to $\mathbb{R}$, where it must vanish, and the 2-group that is left would need a quadratic extension of $\mathbb{C}$.

::: figure fig:ftgt-fta {fig=a5-ftgt-fta width=0.7}
The proof of @thm:ftgt-fta as two towers over $\mathbb{R}$ inside a Galois extension $L$ with $\lvert\operatorname{Gal}(L/\mathbb{R})\rvert = 2^km$, $m$ odd. Right: the fixed field $L^P$ of a Sylow 2-subgroup has odd degree $m$ over $\mathbb{R}$, so $m = 1$. Left: a field $E'$ of degree 2 over $\mathbb{C}$ would come from a subgroup of index 2, and it cannot exist, so $L = \mathbb{C}$.
:::

## Constructible numbers

@sec:rcc-converse stated without proof that a number is constructible exactly when the splitting field of its minimal polynomial has degree a power of 2. The fundamental theorem gives the proof.

::: theorem thm:ftgt-constructible-2group (Constructible numbers and 2-groups) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
Let $z \in \mathbb{C}$ be algebraic over $\mathbb{Q}$, and let $L \subset \mathbb{C}$ be the splitting field over $\mathbb{Q}$ of its minimal polynomial. Then $z$ is constructible exactly when $[L : \mathbb{Q}]$ is a power of 2, that is, when $\operatorname{Gal}(L/\mathbb{Q})$ is a 2-group.
:::

::: proof
Suppose $[L : \mathbb{Q}] = 2^k$, and let $G = \operatorname{Gal}(L/\mathbb{Q})$. Since $L/\mathbb{Q}$ is Galois, $\lvert G\rvert = 2^k$. By @prop:jh-p-group-series there are subgroups $G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_k = \{1\}$ with $\lvert G_i\rvert = 2^{k-i}$. Let $K_i = L^{G_i}$. By @thm:ftgt-fundamental, $\mathbb{Q} = K_0 \subset K_1 \subset \dots \subset K_k = L$ and $[L : K_i] = 2^{k-i}$, so each step has degree 2. This is a tower of quadratic extensions with $z \in L$ at the top, so $z$ is constructible by @thm:rcc-tower.

Conversely, let $z$ be constructible. By @thm:rcc-tower there is a tower $\mathbb{Q} = K_0 \subset \dots \subset K_n$ in $\mathbb{C}$ with $z \in K_n$ and $K_i = K_{i-1}(\alpha_i)$, where $\alpha_i^2 = d_i \in K_{i-1}$. Let $M \subset \mathbb{C}$ be the splitting field over $\mathbb{Q}$ of the product of the distinct polynomials among $m_{\alpha_1}, \dots, m_{\alpha_n}$. It is Galois over $\mathbb{Q}$; let $G = \operatorname{Gal}(M/\mathbb{Q})$. By @prop:ftgt-orbit-minpoly the roots of $m_{\alpha_i}$ are the $\sigma(\alpha_i)$ with $\sigma \in G$, so these generate $M$.

Let $F_i = \mathbb{Q}(\sigma(\alpha_j) : \sigma \in G, \ j \leq i)$, so that $F_0 = \mathbb{Q}$ and $F_n = M$. The element $d_i$ is a polynomial in $\alpha_1, \dots, \alpha_{i-1}$ with rational coefficients. So $\sigma(d_i)$ is the same polynomial in $\sigma(\alpha_1), \dots, \sigma(\alpha_{i-1})$, and it lies in $F_{i-1}$. Each $\sigma(\alpha_i)$ is a square root of $\sigma(d_i)$. So $F_i$ comes from $F_{i-1}$ by adjoining square roots one at a time, and each step has degree 1 or 2. Hence $[M : \mathbb{Q}]$ is a power of 2.

The field $M$ is normal over $\mathbb{Q}$ and contains $z \in K_n$, so it contains every root of the minimal polynomial of $z$, and $L \subseteq M$. By the tower law $[L : \mathbb{Q}]$ divides $[M : \mathbb{Q}]$, so it is a power of 2.
:::

The theorem settles what the degree could not. A root of $x^4 - x - 1$ has degree 4. Chapter 10 shows that its splitting field has group $S_4$, of order 24, so the root is not constructible. On the other side, a root of $x^4 - 4x^2 + 2$ is $\sqrt{2 + \sqrt 2} = 2\cos(\pi/8)$. Its splitting field $\mathbb{Q}(\sqrt{2 + \sqrt 2})$ has degree 4, and the theorem agrees with the construction by two square roots.

## Composite fields

When two Galois extensions are put together, their groups combine. The next proposition is the tool, and Chapters 7 and 8 use it often.

::: proposition prop:ftgt-compositum (Galois groups of composite fields) {lean="none: the proof is long and is left to a later pass"}
Let $K \subseteq L$ and $K \subseteq F$ be fields inside a common field, with $L/K$ finite Galois.

1. $LF/F$ is Galois, and restriction $\sigma \mapsto \sigma|_L$ is an isomorphism $\operatorname{Gal}(LF/F) \to \operatorname{Gal}(L/L \cap F)$. In particular $[LF : F] = [L : L \cap F]$.
2. If $F/K$ is also finite Galois, then $LF/K$ is Galois, and $\sigma \mapsto (\sigma|_L, \sigma|_F)$ is an injective homomorphism $\operatorname{Gal}(LF/K) \to \operatorname{Gal}(L/K) \times \operatorname{Gal}(F/K)$. It is onto exactly when $L \cap F = K$.
:::

::: proof
1. By @thm:ftgt-galois-equiv, $L$ is the splitting field over $K$ of a separable $f \in K[x]$. Then $LF$ is generated over $F$ by the roots of $f$, so it is the splitting field of $f$ over $F$, and $LF/F$ is Galois. Each $\sigma \in \operatorname{Gal}(LF/F)$ fixes $K$ and permutes the roots of $f$, which generate $L$, so $\sigma(L) = L$ and $\sigma|_L \in \operatorname{Gal}(L/K)$. Restriction is a homomorphism. If $\sigma|_L = 1$, then $\sigma$ fixes $L$ and $F$, hence $LF$, so $\sigma = 1$.

Let $H$ be the image. We show $L^H = L \cap F$. Every element of $F$ is fixed by every $\sigma$, so $L \cap F \subseteq L^H$. Conversely, if $a \in L$ is fixed by $H$, then $\sigma(a) = \sigma|_L(a) = a$ for every $\sigma \in \operatorname{Gal}(LF/F)$. By condition (d) of @thm:ftgt-galois-equiv for $LF/F$, $a \in F$. So $L^H = L \cap F$, and by @thm:ftgt-fundamental, $H = \operatorname{Gal}(L/L \cap F)$. The degrees follow by condition (c).

2. Let $L$ and $F$ be the splitting fields over $K$ of separable $f$ and $g$. Then $LF$ is the splitting field of the product of the distinct irreducible factors of $fg$, which is separable. So $LF/K$ is Galois. As in part 1, each $\sigma \in \operatorname{Gal}(LF/K)$ maps $L$ to $L$ and $F$ to $F$. So the map is defined, and it is a homomorphism. An element in its kernel fixes $L$ and $F$, so it is the identity. By part 1 and the tower law,
$$ [LF : K] = [LF : F][F : K] = [L : L \cap F][F : K] . $$
The map is onto exactly when $[LF : K] = [L : K][F : K]$, that is when $[L : L \cap F] = [L : K]$, that is when $L \cap F = K$.
:::

::: example ex:ftgt-compositum (Two composite fields)
1. Let $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ and $F = \mathbb{Q}(\sqrt 5)$. By @prop:ftgt-v4 the quadratic subfields of $L$ are $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(\sqrt 3)$ and $\mathbb{Q}(\sqrt 6)$, and none is $\mathbb{Q}(\sqrt 5)$. So $L \cap F = \mathbb{Q}$, and by part 2, $\operatorname{Gal}(\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5)/\mathbb{Q}) \cong V_4 \times \mathbb{Z}/2$, of order 8.
2. Let $L = \mathbb{Q}(\omega)$ and $F = \mathbb{Q}(\sqrt[3]{2})$. Their degrees 2 and 3 are coprime, so $L \cap F = \mathbb{Q}$ by the tower law. By part 1, $\operatorname{Gal}(\mathbb{Q}(\sqrt[3]{2}, \omega)/\mathbb{Q}(\sqrt[3]{2})) \cong \operatorname{Gal}(\mathbb{Q}(\omega)/\mathbb{Q})$, of order 2. Here $F$ is not Galois over $\mathbb{Q}$, and part 1 does not need it to be.
:::

::: pitfall pit:ftgt-compositum-not-product (The product needs a trivial intersection)
$\mathbb{Q}(\sqrt 2)$ and $\mathbb{Q}(\sqrt 2, \sqrt 3)$ are Galois over $\mathbb{Q}$, with groups of order 2 and 4. Their compositum is $\mathbb{Q}(\sqrt 2, \sqrt 3)$, of degree 4, not 8. The intersection is $\mathbb{Q}(\sqrt 2)$, not $\mathbb{Q}$, and the map of part 2 is not onto.
:::

::: check chk:ftgt-consequences
1. In the proof of @thm:ftgt-fta, why is the degree $[L^P : \mathbb{R}]$ odd?
2. Is $2\cos(2\pi/7)$ constructible? Use the degree of $\mathbb{Q}(\zeta_7)$ and @thm:ftgt-constructible-2group.
3. Find $[\mathbb{Q}(\sqrt 2, i) : \mathbb{Q}(i)]$ by part 1 of @prop:ftgt-compositum.
:::
