---
title: Vector bundles on a curve
---

## Reduction to line bundles

On $\mathbb{P}^1$ each vector bundle is a sum of line bundles (@thm:cpsp-splitting). On other curves this is false. But each bundle has a filtration by line bundles.

::: proposition prop:rrcv-filtration (Filtration by line bundles) {lean="none: the statement is left to a later pass, with the results on curves that use it"}
Let $C$ be an integral regular curve over a field $k$, and let $\mathcal{E}$ be a locally free sheaf of rank $r \geq 1$ on $C$.

1. There are locally free subsheaves $0 = \mathcal{E}_0 \subset \mathcal{E}_1 \subset \dots \subset \mathcal{E}_r = \mathcal{E}$ such that all $\mathcal{E}_i/\mathcal{E}_{i-1}$ are invertible.
2. We have $\deg\mathcal{E} = \deg(\det\mathcal{E})$.
:::

::: proof

1. For large $m$ the sheaf $\mathcal{E}(m)$ has a nonzero section (@thm:sfin-serre). It is a nonzero element $s$ of the generic stalk $\mathcal{E}_\eta$, up to the choice of a basis of $\mathcal{O}_C(m)_\eta$. Let $\mathcal{E}_1 \subset \mathcal{E}$ be the subsheaf of all sections whose germ at $\eta$ lies in the line $K(C)s$. Then $\mathcal{E}/\mathcal{E}_1$ is torsion-free, because it is a subsheaf of $\mathcal{E}_\eta/K(C)s$. The local rings at closed points are discrete valuation rings, and over these finitely generated torsion-free modules are free. So $\mathcal{E}_1$ is invertible, and $\mathcal{E}/\mathcal{E}_1$ is locally free of rank $r - 1$. By induction it has a filtration. Take the preimages in $\mathcal{E}$.
2. The degree is additive (@thm:rrcv-degree), and determinants are multiplicative (@lem:smo-det). So both sides are $\sum_i\deg(\mathcal{E}_i/\mathcal{E}_{i-1})$.
:::

The sheaf $\mathcal{E}_1$ is the *saturation* of the image of the section. Here the section is a map $\mathcal{O}_C(-m) \to \mathcal{E}$. If it has zeros, it is not a subbundle, and $\mathcal{E}_1$ is larger. For a smooth geometrically connected curve of genus $g$ the theorem of Riemann and Roch becomes
$$ h^0(\mathcal{E}) - h^0(\mathcal{E}^\vee \otimes \Omega_C) = \deg(\det\mathcal{E}) + r(1 - g) . $$ {#eq:rrcv-bundles}

The filtration does not determine $\mathcal{E}$. To see what is missing we look at rank $2$. A bundle with the steps $\mathcal{L}$ and $\mathcal{M}$ is an extension of $\mathcal{M}$ by $\mathcal{L}$. After a twist with $\mathcal{M}^\vee$ it is an extension of $\mathcal{O}_C$ by $\mathcal{L} \otimes \mathcal{M}^\vee$. So by @prop:shfc-ext-one it has a class in $H^1(C, \mathcal{L} \otimes \mathcal{M}^\vee)$. We compute the first case where this group is not $0$ for $\mathcal{L} = \mathcal{M}$.

## The first bundle that does not split

::: proposition prop:rrcv-elliptic-extension (Extensions on a curve of genus one) {lean="none: Mathlib has no cohomology of coherent sheaves on a projective curve"}
Let $E$ be a smooth geometrically connected curve of genus $1$ over a field $k$.

1. The equivalence classes of extensions $0 \to \mathcal{O}_E \to \mathcal{F} \to \mathcal{O}_E \to 0$ form the space $H^1(E, \mathcal{O}_E)$, which has dimension $1$. In all extensions that do not split the sheaves $\mathcal{F}$ are isomorphic. We write $\mathcal{F}_2$ for this sheaf.
2. We have $\deg\mathcal{F}_2 = 0$ and $h^0(\mathcal{F}_2) = h^1(\mathcal{F}_2) = 1$.
3. Let $\mathcal{L} \subset \mathcal{F}_2$ be an invertible subsheaf. Then $\deg\mathcal{L} \leq 0$, and the degree is $0$ only for the subsheaf $\mathcal{O}_E$ of the extension. So $\mathcal{F}_2$ is not a direct sum of two invertible sheaves.
:::

::: proof

1. The first claim is @prop:shfc-ext-one, and $h^1(\mathcal{O}_E) = 1$. Let $0 \to \mathcal{O}_E \xrightarrow{i} \mathcal{F} \xrightarrow{q} \mathcal{O}_E \to 0$ have the class $c$, and let $\lambda \in k^\times$. The sequence with the same $\mathcal{F}$ and the maps $i$ and $\lambda^{-1}q$ is exact. A local section that $q$ maps to $\lambda$ is mapped to $1$ by $\lambda^{-1}q$. So this extension has the class $\lambda c$. Since $\dim_k H^1(E, \mathcal{O}_E) = 1$, each nonzero class has the form $\lambda c$ for one $c \neq 0$.
2. The degree is additive. The long exact sequence starts with $0 \to k \to H^0(\mathcal{F}_2) \to k \xrightarrow{\delta} H^1(\mathcal{O}_E)$, and $\delta(1) = c \neq 0$. So $h^0(\mathcal{F}_2) = 1$, and $\chi(\mathcal{F}_2) = 0$.
3. If $q$ is $0$ on $\mathcal{L}$, then $\mathcal{L} \subseteq i(\mathcal{O}_E)$. So $\deg\mathcal{L} \leq 0$, with equality only for $\mathcal{L} = i(\mathcal{O}_E)$ (@cor:rrcv-sections for $\mathcal{L}^\vee$). If $q$ is not $0$ on $\mathcal{L}$, then $\mathcal{L}^\vee$ has a nonzero section. So $\deg\mathcal{L} \leq 0$, and in the case of equality $q : \mathcal{L} \to \mathcal{O}_E$ is an isomorphism. Then the sequence splits, and this is false. So the degree is negative. In a direct sum $\mathcal{L}_1 \oplus \mathcal{L}_2 = \mathcal{F}_2$ the degrees have the sum $0$. So both are $0$, and both summands are $i(\mathcal{O}_E)$. This is false.
:::

::: figure fig:rrcv-extensions {fig=g14-rrcv-extensions width=0.9}
The line of extension classes of $\mathcal{O}_E$ by $\mathcal{O}_E$. The point $0$ is the direct sum. All other points are different extensions, and they have the same bundle.
:::

The group of extension classes is a line, but there are only two bundles on it (@fig:rrcv-extensions). An automorphism of the quotient moves the class and keeps the bundle.

::: example ex:rrcv-two-bundles (Three bundles of degree 0)
Let $P$ be a rational point on $E$. The bundles $\mathcal{O}_E \oplus \mathcal{O}_E$, $\mathcal{F}_2$ and $\mathcal{O}_E(P) \oplus \mathcal{O}_E(-P)$ have the same rank $2$ and the same determinant $\mathcal{O}_E$. The numbers $h^0$ are $2$, $1$ and $1$. So $h^0$ does not separate the last two. But the third has a subsheaf of degree $1$, and $\mathcal{F}_2$ has none. On $\mathbb{P}^1$ the group $\operatorname{Ext}^1(\mathcal{O}, \mathcal{O}) = H^1(\mathcal{O})$ is $0$, so there is no bundle like $\mathcal{F}_2$. The bundles $\mathcal{O}(1) \oplus \mathcal{O}(-1)$ and $\mathcal{O} \oplus \mathcal{O}$ exist there too.
:::

The quotient of the degree by the rank, the *slope*, is $0$ for all three bundles. A bundle is *semistable* if no nonzero subsheaf has a larger slope. The first two are semistable, and the third is not. In the family of all extensions the class can go to $0$, and there the bundle jumps from $\mathcal{F}_2$ to $\mathcal{O}_E \oplus \mathcal{O}_E$. So the isomorphism classes of all bundles are not the points of a separated space. The theory of moduli in G23 restricts to semistable bundles, and it identifies bundles such as these two.

::: check chk:rrcv-bundles

1. Let $C$ be a smooth geometrically connected curve of genus $g$. Find $\chi(\mathcal{E}^\vee \otimes \mathcal{E})$ for $\mathcal{E}$ of rank $r$.
2. Let $P$ be a rational point of $E$. Find $h^0(\mathcal{F}_2(P))$ and $h^0(\mathcal{F}_2(-P))$.
3. Which step of the proof of @prop:rrcv-filtration fails on a curve with a node?
:::
