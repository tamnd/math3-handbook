---
title: Free resolutions, Ext and Tor
---

This section builds the groups $\operatorname{Ext}(A, G)$ and $\operatorname{Tor}(A, G)$ from a presentation of $A$ by free groups. They measure effects such as the class $\sigma + \tau$ of Section 9.2.

## Free resolutions

::: definition def:coh-resolution (Free resolution)
A **free resolution of an abelian group** $A$ is an exact sequence
$$ 0 \to F_1 \xrightarrow{r} F_0 \xrightarrow{q} A \to 0 $$ {#eq:coh-resolution}
in which $F_0$ and $F_1$ are free abelian groups.
:::

::: lean def:coh-resolution
:::

For the cyclic group $\mathbb{Z}/n$ with $n \ge 1$ the sequence $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$ is a free resolution, drawn for $n = 3$ in @fig:coh-resolution.

Each abelian group has a free resolution. Let $F_0$ be free on the elements of $A$, and let $q$ send each basis element to the element it names (@prop:modh-quotient-of-free). Its kernel $F_1$ is free by the next proposition, which extends @thm:fab-subgroup-free to free abelian groups of any rank.

::: proposition prop:coh-subgroup-free (Subgroups of free abelian groups are free) {lean="none: Mathlib has this result only for free abelian groups of finite rank"}
Every subgroup of a free abelian group is free.
:::

::: proof
Let $F$ be free with a basis $(e_i)_{i \in I}$, and let $H \subseteq F$ be a subgroup. For $J \subseteq I$ let $F_J$ be the subgroup spanned by the $e_i$ with $i \in J$, and let $H_J = H \cap F_J$. Let $P$ be the set of pairs $(J, B)$ in which $J \subseteq I$ and $B$ is a basis of $H_J$. Order $P$ by $(J, B) \le (J', B')$ when $J \subseteq J'$ and $B \subseteq B'$. The pair $(\emptyset, \emptyset)$ lies in $P$.

Let $(J_k, B_k)$ be a chain in $P$, and let $J$ and $B$ be the unions. A finite subset of $B$ lies in one $B_k$, so $B$ is independent. An element of $H_J$ is a finite sum of basis vectors $e_i$, so it lies in one $F_{J_k}$, and it is a sum of elements of $B_k$. So $(J, B)$ lies in $P$, and it is an upper bound of the chain. By Zorn's lemma (@thm:fld-zorn), $P$ has a maximal element $(J, B)$.

Suppose that $J \ne I$, and choose $i \notin J$. Let $J' = J \cup \{ i \}$, and let $c \colon F_{J'} \to \mathbb{Z}$ give the coefficient of $e_i$. The image $c(H_{J'})$ is a subgroup of $\mathbb{Z}$, so it is $d \mathbb{Z}$ for some $d \ge 0$. If $d = 0$, then $H_{J'} = H_J$, and $(J', B)$ lies in $P$ above $(J, B)$. If $d > 0$, choose $h \in H_{J'}$ with $c(h) = d$. For $x \in H_{J'}$ we have $c(x) = m d$ for an integer $m$, and $x - m h$ lies in $H_J$. So $B \cup \{ h \}$ spans $H_{J'}$. It is independent, since $c$ kills $B$ and $c(h) \ne 0$. Then $(J', B \cup \{ h \})$ lies in $P$ above $(J, B)$. In both cases $(J, B)$ is not maximal, a contradiction. So $J = I$, and $B$ is a basis of $H_I = H$.
:::

::: figure fig:coh-resolution {fig=g5-coh-resolution width=0.85}
The free resolution $0 \to \mathbb{Z} \xrightarrow{3} \mathbb{Z} \to \mathbb{Z}/3 \to 0$. The first map sends each integer on the top line to three times it on the middle line. The second map sends the multiples of $3$ to the class $\bar{0}$ of $\mathbb{Z}/3$, and it colors the other integers by their classes $\bar{1}$ and $\bar{2}$.
:::

## Ext and Tor

Let $0 \to F_1 \xrightarrow{r} F_0 \to A \to 0$ be a free resolution, and let $G$ be an abelian group. A map $f \colon F_1 \to F_0$ gives $f^*(\varphi) = \varphi \circ f$ on the groups $\operatorname{Hom}(\cdot, G)$ of homomorphisms into $G$.

::: definition def:coh-ext (The group Ext)
For a free resolution $0 \to F_1 \xrightarrow{r} F_0 \to A \to 0$ and an abelian group $G$, the group
$$ \operatorname{Ext}(A, G) = \operatorname{coker} \big( r^* \colon \operatorname{Hom}(F_0, G) \to \operatorname{Hom}(F_1, G) \big) $$ {#eq:coh-ext}
is the **Ext group** of $A$ and $G$.
:::

::: lean def:coh-ext
:::

::: definition def:coh-tor (The group Tor)
For a free resolution $0 \to F_1 \xrightarrow{r} F_0 \to A \to 0$ and an abelian group $G$, the group
$$ \operatorname{Tor}(A, G) = \ker \big( r \otimes 1 \colon F_1 \otimes G \to F_0 \otimes G \big) $$ {#eq:coh-tor}
is the **Tor group** of $A$ and $G$.
:::

::: lean def:coh-tor
:::

The sequence $0 \to \operatorname{Hom}(A, G) \to \operatorname{Hom}(F_0, G) \to \operatorname{Hom}(F_1, G)$ is exact: a map on $F_0$ that kills $r(F_1)$ is a map on $A$. The map $r^*$ need not be onto, and $\operatorname{Ext}$ is its failure to be onto. In the same way $F_1 \otimes G \to F_0 \otimes G \to A \otimes G \to 0$ is exact by @lem:coh-right-exact, and $\operatorname{Tor}$ is the failure of $r \otimes 1$ to be injective.

::: theorem thm:coh-ext-well-defined (Ext and Tor do not depend on the resolution) {lean="none: this library has not stated it yet"}
Let $0 \to F_1 \xrightarrow{r} F_0 \xrightarrow{q} A \to 0$ and $0 \to F'_1 \xrightarrow{r'} F'_0 \xrightarrow{q'} A' \to 0$ be free resolutions, and let $\alpha \colon A \to A'$ be a homomorphism.

1. There are maps $f_0 \colon F_0 \to F'_0$ and $f_1 \colon F_1 \to F'_1$ with $q' f_0 = \alpha q$ and $r' f_1 = f_0 r$.
2. The maps that $f_1$ induces on $\operatorname{Ext}(\cdot, G)$ and on $\operatorname{Tor}(\cdot, G)$ do not depend on the choice of $f_0$ and $f_1$.
3. For $A = A'$ and $\alpha = 1$ these maps are isomorphisms. So $\operatorname{Ext}(A, G)$ and $\operatorname{Tor}(A, G)$ are well defined up to a unique isomorphism, and $\alpha$ induces maps $\alpha^* \colon \operatorname{Ext}(A', G) \to \operatorname{Ext}(A, G)$ and $\alpha_* \colon \operatorname{Tor}(A, G) \to \operatorname{Tor}(A', G)$.
:::

::: proof
1. Let $(e_i)$ be a basis of $F_0$. Since $q'$ is onto, choose $x_i \in F'_0$ with $q'(x_i) = \alpha q(e_i)$, and let $f_0(e_i) = x_i$ (@thm:modh-free-universal). Then $q' f_0 = \alpha q$ on the basis, so on $F_0$. For $y \in F_1$ we have $q' f_0 r(y) = \alpha q r(y) = 0$. So $f_0 r(y)$ lies in the kernel of $q'$, which is the image of the injective map $r'$. Let $f_1(y)$ be the one element with $r' f_1(y) = f_0 r(y)$. This $f_1$ is a homomorphism.
2. Let $(g_0, g_1)$ be another choice. Then $q'(f_0 - g_0) = 0$, so $f_0 - g_0$ takes values in $r'(F'_1)$. Since $r'$ is injective, there is one map $s \colon F_0 \to F'_1$ with $r' s = f_0 - g_0$. Then $r' s r = (f_0 - g_0) r = r' (f_1 - g_1)$, so $s r = f_1 - g_1$. For $\varphi \in \operatorname{Hom}(F'_1, G)$ this gives $f_1^* \varphi - g_1^* \varphi = \varphi s r = r^* (\varphi s)$, an element of the image of $r^*$. So $f_1^*$ and $g_1^*$ agree on $\operatorname{Ext}$. For $x \in \operatorname{Tor}(A, G)$, that is $x \in F_1 \otimes G$ with $(r \otimes 1)(x) = 0$, we get $(f_1 \otimes 1)(x) - (g_1 \otimes 1)(x) = (s \otimes 1)(r \otimes 1)(x) = 0$. Also $f_1^*$ maps the image of $r'^*$ into the image of $r^*$, and $f_1 \otimes 1$ maps the kernel of $r \otimes 1$ into the kernel of $r' \otimes 1$, since $r' f_1 = f_0 r$. So the induced maps exist.
3. Take maps $(f_0, f_1)$ from the first resolution to the second over $1_A$, and maps $(g_0, g_1)$ back. The composite $(g_0 f_0, g_1 f_1)$ lies over $1_A$, as does the identity of the first resolution. By part 2 they induce the same map, which is the identity. The same holds in the other order. So the induced maps are inverse isomorphisms. By part 2 they do not depend on the choices.
:::

::: proposition prop:coh-ext-cyclic (Ext of cyclic groups) {lean="none: the proof needs the independence of Ext and Tor from the resolution, which this library has not stated yet"}
Let $A$, $A'$ and $G$ be abelian groups and $n \ge 1$.

1. If $A$ is free, then $\operatorname{Ext}(A, G) = 0$.
2. $\operatorname{Ext}(\mathbb{Z}/n, G) \cong G / n G$. In particular $\operatorname{Ext}(\mathbb{Z}/n, \mathbb{Z}) \cong \mathbb{Z}/n$ and $\operatorname{Ext}(\mathbb{Z}/n, \mathbb{Z}/m) \cong \mathbb{Z}/\gcd(m, n)$.
3. $\operatorname{Ext}(A \oplus A', G) \cong \operatorname{Ext}(A, G) \oplus \operatorname{Ext}(A', G)$.
:::

::: proof
1. Use the resolution $0 \to 0 \to A \to A \to 0$. Then $\operatorname{Hom}(F_1, G) = 0$.
2. Use the resolution $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$. A map $\varphi \colon \mathbb{Z} \to G$ is given by $g = \varphi(1)$, so $\operatorname{Hom}(\mathbb{Z}, G) \cong G$. Under this identification $r^*$ is multiplication by $n$ on $G$, since $(\varphi \circ n)(1) = n g$. Its cokernel is $G / n G$. For $G = \mathbb{Z}/m$ the group $G / n G$ is $\mathbb{Z}/m \otimes \mathbb{Z}/n \cong \mathbb{Z}/\gcd(m, n)$ by @lem:coh-tensor-rules.
3. The direct sum of two free resolutions is a free resolution of $A \oplus A'$. The map $r^*$ for the sum is the direct sum of the two maps $r^*$, and so is its cokernel.
:::

::: proposition prop:coh-tor-cyclic (Tor of cyclic groups) {lean="none: the proof needs the independence of Ext and Tor from the resolution, which this library has not stated yet"}
Let $A$, $A'$ and $G$ be abelian groups and $n \ge 1$.

1. If $A$ is free, then $\operatorname{Tor}(A, G) = 0$.
2. $\operatorname{Tor}(\mathbb{Z}/n, G) \cong \{ g \in G : n g = 0 \}$. In particular $\operatorname{Tor}(\mathbb{Z}/n, \mathbb{Z}) = 0$ and $\operatorname{Tor}(\mathbb{Z}/n, \mathbb{Z}/m) \cong \mathbb{Z}/\gcd(m, n)$.
3. $\operatorname{Tor}(A \oplus A', G) \cong \operatorname{Tor}(A, G) \oplus \operatorname{Tor}(A', G)$.
:::

::: proof
1. Use the resolution with $F_1 = 0$.
2. Use the resolution $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$. By rule 1 of @lem:coh-tensor-rules, $r \otimes 1$ is multiplication by $n$ on $G$. Its kernel is the set of $g$ with $n g = 0$. In $\mathbb{Z}$ that set is $0$. In $\mathbb{Z}/m$ with $d = \gcd(m, n)$, the class $[k]$ satisfies $n k \equiv 0 \pmod m$ exactly when $(m/d) \mid k$. These classes form the cyclic subgroup of order $d$ generated by $[m/d]$.
3. As for $\operatorname{Ext}$, with kernels in place of cokernels.
:::

A finitely generated group $A$ is $\mathbb{Z}^b \oplus \mathbb{Z}/t_1 \oplus \dots \oplus \mathbb{Z}/t_k$ (@thm:fab-structure). So the two propositions give
$$ \operatorname{Ext}(A, \mathbb{Z}) \cong \mathbb{Z}/t_1 \oplus \dots \oplus \mathbb{Z}/t_k , \qquad \operatorname{Tor}(A, \mathbb{Z}) = 0 . $$ {#eq:coh-ext-z}
For two cyclic groups, $\operatorname{Hom}(\mathbb{Z}/m, \mathbb{Z}/n)$ (@prop:modh-hom-cyclic), $\mathbb{Z}/m \otimes \mathbb{Z}/n$, $\operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/n)$ and $\operatorname{Tor}(\mathbb{Z}/m, \mathbb{Z}/n)$ are all cyclic of order $\gcd(m, n)$ (@fig:coh-ext-table).

::: figure fig:coh-ext-table {fig=g5-coh-ext-table width=0.85}
The groups $\operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/n)$ in (a) and $\operatorname{Tor}(\mathbb{Z}/m, \mathbb{Z}/n)$ in (b) for $1 \le m, n \le 6$. Each cell gives the order of the group, and a darker cell has a larger order. Both grids are the table of $\gcd(m, n)$.
:::

The name $\operatorname{Ext}$ comes from the extensions $0 \to G \to E \to A \to 0$, which $\operatorname{Ext}(A, G)$ classifies (@exr:coh-group-extensions). The name $\operatorname{Tor}$ comes from torsion: for a finitely generated group $A$, $\operatorname{Tor}(A, \mathbb{Q}/\mathbb{Z})$ is the torsion subgroup of $A$ (@exr:coh-ext-tor-cyclic).

Let $A = \mathbb{Z}^m / P \mathbb{Z}^k$ for an integer matrix $P$ with independent columns (@def:modh-presentation). Then $0 \to \mathbb{Z}^k \xrightarrow{P} \mathbb{Z}^m \to A \to 0$ is a free resolution, and $r^*$ is the transpose $P^T$. So $\operatorname{Ext}(A, \mathbb{Z}) \cong \mathbb{Z}^k / P^T \mathbb{Z}^m$, and $P^T$ has the invariant factors of $P$.

::: check chk:coh-ext
1. Compute $\operatorname{Ext}(\mathbb{Z}/6 \oplus \mathbb{Z}, \mathbb{Z}/4)$ and $\operatorname{Tor}(\mathbb{Z}/6 \oplus \mathbb{Z}, \mathbb{Z}/4)$.
2. Compute $\operatorname{Ext}(\mathbb{Z}/n, \mathbb{Q})$ and $\operatorname{Tor}(\mathbb{Z}/n, \mathbb{Q})$.
3. Give a free resolution of $\mathbb{Z}/2 \oplus \mathbb{Z}/3$ with $F_0 = F_1 = \mathbb{Z}$.
:::
