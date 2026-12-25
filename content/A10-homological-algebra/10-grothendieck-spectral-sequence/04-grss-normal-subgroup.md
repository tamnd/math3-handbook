---
title: A normal subgroup
---

## The spectral sequence of Lyndon, Hochschild and Serre

Let $N$ be a normal subgroup of $G$, and $Q = G/N$. By @eq:grss-opening the functor $A \mapsto A^G$ is the composite of $A \mapsto A^N$, from $G$-modules to $Q$-modules, and $B \mapsto B^Q$.

::: theorem thm:grss-lhs (Lyndon, Hochschild, Serre) {lean="none: Mathlib has no the Lyndon Hochschild Serre spectral sequence"}
Let $A$ be a $G$-module. The groups $H^q(N, A)$ and $H_q(N, A)$ are $Q$-modules in a natural way, and there are natural first quadrant spectral sequences
$$ E_2^{p,q} = H^p(Q, H^q(N, A)) \Rightarrow H^{p+q}(G, A) , \qquad E^2_{p,q} = H_p(Q, H_q(N, A)) \Rightarrow H_{p+q}(G, A) . $$ {#eq:grss-lhs}
:::

::: proof
A $Q$-module $B$ is a $G$-module through $G \to Q$, and this functor is exact. A homomorphism of $G$-modules $B \to A$ has its image in $A^N$. So this functor is left adjoint to $A \mapsto A^N$, and $A \mapsto A^N$ sends injective modules to injective modules (@prop:resl-adjoint). So @thm:grss-grothendieck applies. The limit is $H^{p+q}(G, A)$, and the second page is $H^p(Q, R^q(-)^N(A))$.

It remains to compute $R^q(-)^N(A)$ as a group. An injective $G$-module is injective as an $N$-module, since the restriction to $N$ has the exact left adjoint $\mathbb{Z}[G] \otimes_{\mathbb{Z}[N]} -$. So an injective resolution $I$ of the $G$-module $A$ is one of the $N$-module $A$, and $H^q(I^N) = H^q(N, A)$. The group $Q$ acts on $I^N$, and so on $H^q(N, A)$.

For homology, $A \mapsto A_N$ is left adjoint to the same exact functor from $Q$-modules to $G$-modules, so it sends projective modules to projective modules. Also $A_G = (A_N)_Q$, and a projective $G$-module is projective over $N$. Now use @eq:grss-left.
:::

This is the **Lyndon-Hochschild-Serre spectral sequence** (@fig:grss-lhs). For computations we need the action of $Q$ on cochains.

::: figure fig:grss-lhs {fig=a10-grss-lhs width=0.95}
The second page for a normal subgroup $N$ with quotient $Q$. The lower edge has the cohomology of $Q$ with values in $A^N$, and the left edge has the invariants of $Q$ on the cohomology of $N$.
:::

::: proposition prop:grss-action-rows (The action on the rows) {lean="none: the statement uses the Lyndon Hochschild Serre spectral sequence, which Mathlib does not have"}
Let $x \in Q$ be the class of $g \in G$. On cochains $f\colon N^q \to A$ the action of $x$ on $H^q(N, A)$ is
$$ (g \cdot f)(n_1, \dots, n_q) = g\, f(g^{-1}n_1g, \dots, g^{-1}n_qg) . $$ {#eq:grss-action}
:::

::: proof
Let $P \to \mathbb{Z}$ be the bar resolution over $\mathbb{Z}[G]$. It is a projective resolution over $\mathbb{Z}[N]$ too. The group $G$ acts on $\operatorname{Hom}_N(P, A)$ by $(gh)(y) = g\,h(g^{-1}y)$, and $N$ acts as the identity. So the groups $H^q(\operatorname{Hom}_N(P, A))$ are $Q$-modules, and they form a delta functor from $G$-modules to $Q$-modules. For $q > 0$ they are $0$ on injective modules, and for $q = 0$ they are $A^N$ with its action. By @thm:drvf-universal this delta functor is universal, and so it is isomorphic to the one in @thm:grss-lhs, with the same action of $Q$.

It remains to write the action on $N$-cochains. In homogeneous form an element of $\operatorname{Hom}_N(P_q, A)$ is a function $h$ on $G^{q+1}$ with $h(nx_0, \dots, nx_q) = n\,h(x_0, \dots, x_q)$. Restriction to $N^{q+1}$ gives the cochains of $N$. The right multiplication $\rho(x_0, \dots, x_q) = (x_0g, \dots, x_qg)$ commutes with $G$, and it lifts the identity of $\mathbb{Z}$. So $h\rho$ and $h$ are cohomologous, by @thm:resl-comparison. But $(gh\rho)(x_0, \dots, x_q) = g\,h(g^{-1}x_0g, \dots, g^{-1}x_qg)$. This is the homogeneous form of @eq:grss-action.
:::

For example let $N$ act on $A$ as the identity. Then $Q$ acts on $H^1(N, A) = \operatorname{Hom}(N, A)$ by $(g\varphi)(n) = g\varphi(g^{-1}ng)$. If $N$ is also central in $G$, then $(g\varphi)(n) = g\varphi(n)$.

## Inflation and restriction

Let $f$ be a cochain of $Q$ with values in $A^N$. We compose it with $G \to Q$ and get a cochain of $G$ with values in $A$. This defines the *inflation* $\operatorname{inf}\colon H^n(Q, A^N) \to H^n(G, A)$.

::: corollary cor:grss-inflation-restriction (Inflation-restriction sequence) {lean="none: Mathlib has only the first three terms, in degree one"}
Let $n \geq 1$, and let $H^q(N, A) = 0$ for $0 < q < n$. Then
$$ 0 \to H^n(Q, A^N) \xrightarrow{\ \operatorname{inf}\ } H^n(G, A) \xrightarrow{\ \operatorname{res}\ } H^n(N, A)^Q \xrightarrow{\ d_{n+1}\ } H^{n+1}(Q, A^N) \xrightarrow{\ \operatorname{inf}\ } H^{n+1}(G, A) $$ {#eq:grss-inflation-restriction}
is exact. In particular this holds for $n = 1$ without a condition on $A$.
:::

::: proof
Between the rows $0$ and $n$ all places are $0$. So the first differential that touches the place $(0, n)$ is $d_{n+1}\colon E_2^{0,n} \to E_2^{n+1,0}$. In the total degree $n$ only the places $(n, 0)$ and $(0, n)$ remain. No nonzero differential arrives at $(n, 0)$, and only $d_{n+1}$ arrives at $(n + 1, 0)$. So the sequence with the edge morphisms is exact, as in the proof of @thm:spsq-five-term.

*The edges.* By @prop:grss-edges the second map sends the class of a cocycle of $I^G$ to its class in $H^n(I^N)$, and this is restriction. For the first map let $B$ be a $Q$-module, seen as a $G$-module. An injective resolution $B \to J$ of $Q$-modules and an injective resolution $B \to I$ of $G$-modules have a morphism $\varphi\colon J \to I$ of complexes of $G$-modules over $B$. By @prop:grss-edges the edge morphism is $H^n(Q, B) = H^n(J^Q) \to H^n(I^G) = H^n(G, B)$. It commutes with the connecting morphisms, and it is the identity in degree $0$. The same is true for inflation. The delta functor $H^\ast(Q, -)$ is universal, so both are equal. For $B = A^N$ we compose with $H^n(G, A^N) \to H^n(G, A)$ and use naturality.
:::

This is the **inflation-restriction sequence** (@fig:grss-inflation). In degree $1$ it needs no theorem: a crossed homomorphism on $G$ that is $0$ on $N$ is a function on $Q$. The map $d_{n+1}$ from the left edge to the lower edge has a name for every first quadrant spectral sequence. The **transgression** is the differential $d_{n+1}\colon E_{n+1}^{0,n} \to E_{n+1}^{n+1,0}$. Its source is a subobject of $E_2^{0,n}$ and its target is a quotient of $E_2^{n+1,0}$.

::: figure fig:grss-inflation {fig=a10-grss-inflation width=0.95}
Inflation and restriction as edges, for $n = 2$ and $H^1(N, A) = 0$. The row $q = 1$ is empty, so $d_3$ is the first differential that leaves $(0, 2)$. It is the transgression.
:::

::: check chk:grss-lhs
1. Let $H^q(N, A) = 0$ for all $q > 0$. What is $H^n(G, A)$?
2. Let $N$ be a free group. Which rows can be nonzero?
3. Let $G = N \times Q$ and let $A$ be a trivial $G$-module. Show that $\operatorname{res}\colon H^n(G, A) \to H^n(N, A)$ is onto. What follows for the transgressions?
:::
