---
title: First Chow groups
---

## A closed subscheme and its complement

::: proposition prop:chgr-excision (Excision) {lean="none: left to a later pass"}
Let $i : Z \to X$ be a closed subscheme and $j : U \to X$ the open immersion of the complement. For each $k$ the sequence
$$ A_k(Z) \xrightarrow{\ i_\ast\ } A_k(X) \xrightarrow{\ j^\ast\ } A_k(U) \to 0 $$ {#eq:chgr-excision}
is exact.
:::

::: proof
A subvariety of $X$ of dimension $k$ either lies in $Z$ or meets $U$. In the second case it is the closure of its intersection with $U$. So the sequence $0 \to Z_k(Z) \to Z_k(X) \to Z_k(U) \to 0$ is exact. Hence $j^\ast$ is onto and $j^\ast i_\ast = 0$. Let $\alpha \in Z_k(X)$ with $j^\ast\alpha = \sum_i\operatorname{div}_{W_i}(r_i)$ for subvarieties $W_i$ of $U$. Let $\overline{W_i}$ be the closure of $W_i$ in $X$. It has the same function field and the same local rings at the points of $U$. So $\alpha - \sum_i\operatorname{div}_{\overline{W_i}}(r_i)$ restricts to $0$ on $U$. It lies in $Z_k(Z)$, with the same class as $\alpha$.
:::

The map $i_\ast$ need not be injective. For $Z = \{0, \infty\} \subset \mathbb{P}^1$ the group $A_0(Z)$ is $\mathbb{Z}^2$, but $[0] - [\infty] = \operatorname{div}(t)$ is $0$ in $A_0(\mathbb{P}^1)$.

## Affine bundles

A morphism $p : E \to X$ is an *affine bundle* of rank $n$ if $X$ has an open cover by sets $U$ with $p^{-1}(U) \cong U \times \mathbb{A}^n$ over $U$. Vector bundles are examples.

::: proposition prop:chgr-affine-bundle (Affine bundles) {lean="none: left to a later pass"}
Let $p : E \to X$ be an affine bundle of rank $n$. The map $p^\ast : A_k(X) \to A_{k+n}(E)$ is onto for each integer $k$.
:::

::: proof
*Reduction.* If the claim is false for some $E \to X$, then there is a smallest closed subscheme of $X$ for which it is false, since $X$ is Noetherian. So we may assume that it holds over all closed subschemes $Z \neq X$, and $X \neq \emptyset$. Let $U$ be a nonempty affine open set over which $E$ is trivial, and let $Z$ be its complement. By @thm:chgr-pull-back $p^\ast$ maps the exact sequence @eq:chgr-excision for $Z$ and $X$ to the one for $p^{-1}(Z)$ and $E$, and the squares commute. If the maps for $Z$ and for $U$ are onto, then so is the one for $X$. So it is enough to show the claim for an affine $X$ and $E = X \times \mathbb{A}^n$. The projection is a composite of projections $X \times \mathbb{A}^m \to X \times \mathbb{A}^{m-1}$. So let $n = 1$.

*One variable.* Let $V \subseteq X \times \mathbb{A}^1$ be a subvariety of dimension $k + 1$. We show that $[V]$ is in the image. We may replace $X$ by the closure of $p(V)$. So $X = \operatorname{Spec}A$ is a variety with the function field $L$, and $V$ maps onto a dense subset. Then $\dim X$ is $k$ or $k + 1$. If it is $k$, then $V = X \times \mathbb{A}^1$ and $[V] = p^\ast[X]$. Let $\dim X = k + 1$. The generic point of $V$ is a closed point of the generic fibre $\mathbb{A}^1_L$. So it is given by a prime ideal $(r) \neq 0$ of $L[t]$. We have $\operatorname{div}_{X \times \mathbb{A}^1}(r) = [V] + \sum_i n_i[V_i]$, where no $V_i$ has a dense image in $X$: the subvarieties of codimension $1$ with a dense image are the closed points of $\mathbb{A}^1_L$, and $r$ has the order $1$ at one of them and the order $0$ at the others. Let $T_i$ be the closure of $p(V_i)$. Then $\dim T_i \leq k$, and $V_i \subseteq T_i \times \mathbb{A}^1$ has dimension $k + 1$. So $V_i = p^{-1}(T_i)$, and $[V] = -\sum_i n_ip^\ast[T_i]$ in $A_{k+1}(E)$.
:::

For vector bundles Chapter 13 shows that $p^\ast$ is injective too.

::: example ex:chgr-affine-space (Affine space)
For $X = \operatorname{Spec}K$ and $E = \mathbb{A}^n$ we get $A_k(\mathbb{A}^n) = 0$ for $k \neq n$. The group $A_n(\mathbb{A}^n)$ is $\mathbb{Z}$ with the generator $[\mathbb{A}^n]$.
:::

## Projective space

For a closed subscheme $Z \subseteq \mathbb{P}^n$ of dimension $k$, the degree $\deg Z$ is $k!$ times the leading coefficient of the Hilbert polynomial (@def:hpol-polynomial). Let $L_k \subseteq \mathbb{P}^n$ be the linear subspace $x_{k+1} = \dots = x_n = 0$.

::: theorem thm:chgr-projective-space (Chow groups of projective space) {lean="none: left to a later pass"}
Let $0 \leq k \leq n$. The group $A_k(\mathbb{P}^n)$ is isomorphic to $\mathbb{Z}$, with the generator $[L_k]$. For a subvariety $V$ of dimension $k$ we have $[V] = \deg V \cdot [L_k]$ in $A_k(\mathbb{P}^n)$.
:::

::: proof
*Generators.* For $k = n$ the claim is clear. For $k < n$ let $H$ be the hyperplane $x_n = 0$. Its complement is $\mathbb{A}^n$, and $A_k(\mathbb{A}^n) = 0$. So $A_k(H) \to A_k(\mathbb{P}^n)$ is onto by @prop:chgr-excision. By induction on $n$ the class $[L_k]$ generates $A_k(\mathbb{P}^n)$.

*The degree of a cycle.* For a coherent sheaf $\mathcal{F}$ with support of dimension at most $k$ let $e_k(\mathcal{F})$ be $k!$ times the coefficient of $m^k$ in $\chi(\mathcal{F}(m))$. Define $\deg : Z_k(\mathbb{P}^n) \to \mathbb{Z}$ by $\deg[V] = \deg V$. We claim that $e_k(\mathcal{F}) = \deg[\mathcal{F}]_k$. Both sides are additive in short exact sequences of such sheaves. They agree on $\mathcal{O}_V$ for each subvariety $V$ of dimension at most $k$: if $\dim V < k$, both are $0$. So they agree on all $\mathcal{F}$, by @lem:sfin-devissage on the scheme $\operatorname{Supp}\mathcal{F}$ with any closed structure on which $\mathcal{F}$ lives.

*Functions have degree 0.* Let $W \subseteq \mathbb{P}^n$ be a subvariety of dimension $k + 1$ and $r \in K(W)^\times$. Then $r$ is the quotient $F/G$ of two forms of the same degree $d$ that are not $0$ on $W$. If a coordinate $x_j$ is not $0$ at the generic point of $V$, then $F/x_j^d$ is an equation of $W \cap V_+(F)$ in $\mathcal{O}_{W,V}$. So
$$ \operatorname{div}_W(F/G) = [W \cap V_+(F)] - [W \cap V_+(G)] . $$ {#eq:chgr-forms}
The sequence $0 \to \mathcal{O}_W(m - d) \to \mathcal{O}_W(m) \to \mathcal{O}_{W \cap V_+(F)}(m) \to 0$ is exact. If $P_W$ has the leading term $\frac{\deg W}{(k+1)!}m^{k+1}$, then the coefficient of $m^k$ in $P_W(m) - P_W(m - d)$ is $\frac{d\deg W}{k!}$. So $\deg[W \cap V_+(F)] = d\deg W$, and the same holds for $G$. Hence $\deg\operatorname{div}_W(r) = 0$.

So $\deg$ is defined on $A_k(\mathbb{P}^n)$. Since $\deg L_k = 1$, the group is $\mathbb{Z}$ with the generator $[L_k]$, and $[V] = \deg V \cdot [L_k]$.
:::

For $k = 0$ the degree of a closed point $P$ is $[\kappa(P) : K]$, and we get the degree of @eq:chgr-degree.

## Four examples

::: example ex:chgr-quadric (The product of two lines)
Let $X = \mathbb{P}^1 \times \mathbb{P}^1$, $F_1 = \{\infty\} \times \mathbb{P}^1$ and $F_2 = \mathbb{P}^1 \times \{\infty\}$. We have $A_2(X) = \mathbb{Z}$. The complement of $F_1$ is $\mathbb{A}^1 \times \mathbb{P}^1$, an affine bundle over $\mathbb{P}^1$. So $A_1(\mathbb{A}^1 \times \mathbb{P}^1)$ is generated by the pull-back of a point, and $A_0(\mathbb{A}^1 \times \mathbb{P}^1) = 0$. By excision $[F_1]$ and $[F_2]$ generate $A_1(X)$, and a rational point on $F_1$ generates $A_0(X)$. The degree shows $A_0(X) = \mathbb{Z}$. The first projection has $p_{1\ast}[F_2] = [\mathbb{P}^1]$ and $p_{1\ast}[F_1] = 0$, and for the second one the roles are exchanged. So $A_1(X) = \mathbb{Z}^2$ with the basis $[F_1], [F_2]$. The diagonal has the class $[F_1] + [F_2]$, because both projections map it isomorphically to $\mathbb{P}^1$.
:::

::: example ex:chgr-conic-complement (The complement of a conic)
Let $C \subset \mathbb{P}^2$ be a smooth conic and $U$ its complement (@fig:chgr-excision). We have $A_1(C) = \mathbb{Z}[C]$, and $[C] = 2[L_1]$ in $A_1(\mathbb{P}^2)$. So $A_1(U) = \mathbb{Z}/2$. A line in $U$ is not the divisor of a function. Twice the line $x = 0$ is the divisor of $x^2/F$, where $F$ is the equation of $C$.

The image of $A_0(C)$ in $A_0(\mathbb{P}^2) = \mathbb{Z}$ consists of the degrees of $0$-cycles on $C$. If $C$ has a rational point, then $A_0(U) = 0$. The conic $x^2 + y^2 + z^2 = 0$ over $\mathbb{R}$ has only points of degree $2$. There $A_0(U) = \mathbb{Z}/2$.
:::

::: figure fig:chgr-excision {fig=g14-chgr-excision width=0.95}
The plane, the conic $C$ and the complement $U$, with the groups $A_1$. The line $L$ meets $C$ in two points. In $U$ its class has the order $2$.
:::

::: example ex:chgr-curves (Curves)
Let $C$ be a normal variety of dimension $1$. Its local rings are fields and discrete valuation rings, so it is locally factorial. Hence $A_0(C) = \operatorname{Cl}(C) \cong \operatorname{Pic}(C)$ (@thm:lbd-factorial). For $\mathbb{P}^1$ this group is $\mathbb{Z}$. For a smooth geometrically connected projective curve $E$ of genus $1$ with a rational point $O$ we get $A_0(E) = \mathbb{Z}[O] \oplus E(K)$ by @prop:rrcv-genus-one. So two different rational points of $E$ are never equivalent.
:::

::: example ex:chgr-nodal (A nodal cubic)
On a singular curve $A_0$ and $\operatorname{Pic}$ are different. Let $C$ be the plane cubic $y^2z = x^2z + x^3$ with $\operatorname{char}K \neq 2$. @exr:chgr-nodal shows $A_0(C) = \mathbb{Z}$. If $K$ is algebraically closed, then $\operatorname{Pic}(C) \cong K^\times \times \mathbb{Z}$ by @thm:rrcv-singular-picard. A cycle does not know how the two branches at the node are glued.
:::

::: check chk:chgr-first-groups

1. Compute $A_0$ and $A_1$ of $\mathbb{P}^2$ without one line, and of $\mathbb{P}^2$ without two different lines.
2. Find the class of the twisted cubic in $A_1(\mathbb{P}^3)$, and the class of the double line $x = y^2 = 0$.
3. Is $A_0(\mathbb{A}^1 \setminus \{0\}) = 0$?
:::
