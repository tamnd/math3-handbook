---
title: Extension and restriction of scalars
---

## Two ways to change the ring

Let $\varphi: R \to S$ be a ring homomorphism. Each left $S$-module $N$ is a left $R$-module by $r \cdot n = \varphi(r)n$. This is [[restriction-of-scalars|restriction of scalars]], as for fields in A2. The ring $S$ is an $(S, R)$-bimodule, with $s \cdot s' \cdot r = ss'\varphi(r)$. So for a left $R$-module $M$, the group $S \otimes_R M$ is a left $S$-module (@prop:tnsm-bimodule). For commutative rings this is extension of scalars (@def:tnsm-extension-of-scalars). The map $\iota: M \to S \otimes_R M$, $m \mapsto 1 \otimes m$, is $R$-linear.

::: theorem thm:hadj-scalars (Extension and restriction of scalars)
Let $\varphi: R \to S$ be a ring homomorphism, $M$ a left $R$-module and $N$ a left $S$-module. The map
$$ \operatorname{Hom}_S(S \otimes_R M, N) \to \operatorname{Hom}_R(M, N), \qquad f \mapsto f\iota , $$
is an isomorphism of abelian groups. Its inverse sends $g$ to the map with $s \otimes m \mapsto s\, g(m)$. So each $R$-linear map $M \to N$ extends to exactly one $S$-linear map $S \otimes_R M \to N$.
:::

::: proof
Apply @thm:hadj-adjunction to the $(S, R)$-bimodule $S$:
$$ \operatorname{Hom}_S(S \otimes_R M, N) \cong \operatorname{Hom}_R(M, \operatorname{Hom}_S(S, N)) . $$
The map $\operatorname{Hom}_S(S, N) \to N$, $h \mapsto h(1)$, is an isomorphism of groups (@prop:modh-hom-from-r). It is $R$-linear for the module structure of part 1 of @thm:hadj-adjunction, since $(rh)(1) = h(\varphi(r)) = \varphi(r)h(1)$. The composite sends $f$ to $m \mapsto \Phi(f)(m)(1) = f(1 \otimes m)$, that is, to $f\iota$. The inverse sends $g$ to the map with $s \otimes m \mapsto h_m(s)$, where $h_m(1) = g(m)$, so $h_m(s) = s\,g(m)$.
:::

::: lean thm:hadj-scalars
:::

::: example ex:hadj-scalars (Changes of ring)
Let $A$ be an abelian group.

1. Along $\mathbb{Z} \to \mathbb{Q}$: for a vector space $V$ over $\mathbb{Q}$, $\operatorname{Hom}_{\mathbb{Q}}(\mathbb{Q} \otimes A, V) \cong \operatorname{Hom}_{\mathbb{Z}}(A, V)$. For finite $A$ both sides are $0$: $\mathbb{Q} \otimes A = 0$ (@prop:tnsm-q-torsion), and $V$ has no element of finite order except $0$.
2. Along $\mathbb{Z} \to \mathbb{F}_p$: $\mathbb{F}_p \otimes A \cong A/pA$ (@thm:tnsm-quotient). So for a vector space $V$ over $\mathbb{F}_p$, $\operatorname{Hom}_{\mathbb{F}_p}(A/pA, V) \cong \operatorname{Hom}_{\mathbb{Z}}(A, V)$. Each additive map $A \to V$ is $0$ on $pA$.
3. Along $\mathbb{R} \to \mathbb{C}$: the complex-linear maps $\mathbb{C}^n \to \mathbb{C}^m$ are the real-linear maps $\mathbb{R}^n \to \mathbb{C}^m$. Both have real dimension $2mn$.
:::

## Induced modules

Let $G$ be a finite group, $H$ a subgroup and $k$ a field. Then $k[H]$ is a subring of $k[G]$ (@def:lmod-group-algebra). A $k[G]$-module is a vector space with an action of $G$ (@prop:lmod-group-action). For a $k[G]$-module $W$, the same space as a $k[H]$-module is written $\operatorname{Res} W$.

::: definition def:hadj-induced-module (Induced module)
Let $H$ be a subgroup of a finite group $G$, $k$ a field and $V$ a $k[H]$-module. The **induced module** is the $k[G]$-module
$$ \operatorname{Ind}_H^G V = k[G] \otimes_{k[H]} V , \qquad g(x \otimes v) = gx \otimes v . $$
:::

::: lean def:hadj-induced-module
:::

Choose representatives $g_1, \dots, g_t$ of the left cosets, $G = g_1 H \cup \dots \cup g_t H$ with $t = [G : H]$. As a right $k[H]$-module, $k[G] = \bigoplus_i g_i k[H]$, and $x \mapsto g_i x$ is an isomorphism $k[H] \to g_i k[H]$. By @prop:tnsm-direct-sums and @prop:tnsm-unit,
$$ \operatorname{Ind}_H^G V = \bigoplus_{i=1}^t g_i \otimes V , \qquad \dim \operatorname{Ind}_H^G V = [G : H] \dim V . $$
For $g \in G$, write $gg_i = g_j h$ with $h \in H$. Then $g(g_i \otimes v) = g_j \otimes hv$. So $g$ permutes the $t$ copies of $V$ as it permutes the cosets, and acts by an element of $H$ inside them.

::: example ex:hadj-induced-s3 (From two elements to $S_3$)
Let $G = S_3$, $H = \{e, (1\,2)\}$ and $V = k$ with each $h \in H$ acting as the identity. Two elements $g$ and $g'$ are in the same coset of $H$ exactly when $g(3) = g'(3)$, so $e$, $(1\,3)$ and $(2\,3)$ are representatives. Put $x_i = g \otimes 1$ for the representative $g$ with $g(3) = i$. Since each $h$ fixes $V$, $g x_i = x_{g(i)}$. So $\operatorname{Ind}_H^G k$ is $k^3$ with $S_3$ permuting the coordinates. @fig:hadj-induced shows the three copies of $V$.
:::

::: figure fig:hadj-induced {fig=a6-hadj-induced width=0.85}
The induced module $\operatorname{Ind}_H^G V$ for $G = S_3$ and $H = \{e, (1\,2)\}$. The three cosets $H$, $(1\,3)H$ and $(2\,3)H$ each carry a copy of $V$. The arrows show the action of $(1\,3)$: it exchanges the copies over $H$ and $(1\,3)H$, and it fixes the copy over $(2\,3)H$, where it acts as $(1\,2) \in H$, since $(1\,3)(2\,3) = (2\,3)(1\,2)$.
:::

::: proposition prop:hadj-frobenius-reciprocity (Frobenius reciprocity)
Let $H$ be a subgroup of a finite group $G$, $V$ a $k[H]$-module and $W$ a $k[G]$-module. Then
$$ \operatorname{Hom}_{k[G]}(\operatorname{Ind}_H^G V, W) \cong \operatorname{Hom}_{k[H]}(V, \operatorname{Res} W), \qquad f \mapsto \bigl(v \mapsto f(1 \otimes v)\bigr) . $$
:::

::: proof
This is @thm:hadj-scalars for the inclusion $k[H] \to k[G]$.
:::

::: lean prop:hadj-frobenius-reciprocity
:::

In @ex:hadj-induced-s3, take $W = k$ with each $g$ acting as the identity. The right side is $\operatorname{Hom}_{k[H]}(k, k) = k$, of dimension $1$. On the left, an $S_3$-linear map $f: k^3 \to k$ has $f(x_i) = f(x_{g(i)})$ for all $g$, so it is a multiple of $x_i \mapsto 1$. Take instead $W = k$ with $g$ acting by its sign, and let $k$ have characteristic other than $2$. The right side is $0$, since $(1\,2)$ acts by $1$ on $V$ and by $-1$ on $W$. On the left, $f(x_3) = f((1\,2)x_3) = -f(x_3)$, so $f(x_3) = 0$, and $x_1 = (1\,3)x_3$ and $x_2 = (2\,3)x_3$ give $f = 0$. A8 uses the dimensions in this rule to compute characters.

::: check chk:hadj-scalars
1. Find the dimension of $\operatorname{Hom}_{\mathbb{Q}}(\mathbb{Q} \otimes (\mathbb{Z}^2 \oplus \mathbb{Z}/3), \mathbb{Q})$.
2. Let $G = \{e, g, g^2, g^3\}$ be cyclic of order $4$ and $H = \{e, g^2\}$. Let $H$ act on $k$ as the identity. Describe $\operatorname{Ind}_H^G k$ with a basis and the action of $g$.
3. Use @prop:hadj-frobenius-reciprocity to find $\dim \operatorname{Hom}_{k[S_3]}(k^3, k^3)$ for the module $k^3$ of @ex:hadj-induced-s3.
:::
