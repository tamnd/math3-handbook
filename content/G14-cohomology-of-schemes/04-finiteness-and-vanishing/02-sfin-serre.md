---
title: Finiteness and vanishing
---

## A plane quartic

Let $k$ be a field, and let $X \subset \mathbb{P}^2_k$ be the curve of a form $F$ of degree $4$. Multiplication by $F$ gives the exact sequence
$$ 0 \to \mathcal{O}(m - 4) \to \mathcal{O}(m) \to \mathcal{O}_X(m) \to 0 . $$
For $m \geq 0$ the groups $H^1(\mathcal{O}(m))$ and $H^2(\mathcal{O}(m))$ of the plane are $0$, so $H^1(X, \mathcal{O}_X(m)) \cong H^2(\mathcal{O}(m - 4))$. By @cor:cpsp-numbers the dimension is $3$ for $m = 0$, it is $1$ for $m = 1$, and it is $0$ for all $m \geq 2$.

We learned $H^1$ of the quotient from $H^2$ of the kernel. In the kernel the degree $i$ is larger by one, and for $i > 2$ there is no cohomology on the plane. This is the idea of the proof below: go down from the large $i$.

## The theorem

Let $A$ be a Noetherian ring and $X$ a closed subscheme of $\mathbb{P}^n_A$. As in @thm:qcoh-serre we write $\mathcal{F}(m)$ for $\mathcal{F} \otimes \mathcal{O}_X(m)$. The groups $H^i(X, \mathcal{F})$ are $A$-modules by @thm:shfc-compare.

::: theorem thm:sfin-serre (Finiteness and vanishing) {lean="none: the statement uses coherent sheaves on projective space, which this library has not stated yet"}
Let $A$ be a Noetherian ring, $X$ a closed subscheme of $\mathbb{P}^n_A$ with $n \geq 0$, and $\mathcal{F}$ a coherent sheaf on $X$.

1. The $A$-module $H^i(X, \mathcal{F})$ is finitely generated for each $i \geq 0$, and it is $0$ for $i > n$. This is **Serre's finiteness theorem**.
2. There is an integer $m_0$ such that $H^i(X, \mathcal{F}(m)) = 0$ for all $i > 0$ and all $m \geq m_0$. This is **Serre's vanishing theorem**.
:::

The plan of the proof has four steps:

- move from $X$ to $P = \mathbb{P}^n_A$;
- read the theorem for the sheaves $\mathcal{O}(m)$ from the table of Chapter 3;
- write a coherent sheaf as a quotient of $\mathcal{O}(-q)^r$ with the kernel $\mathcal{K}$;
- go down with $i$: the group $H^{i+1}$ of $\mathcal{K}$ controls $H^i$ of the quotient.

After the proof, @fig:sfin-induction shows a case with nonzero numbers in all rows from $0$ to $3$.

::: proof
*From $X$ to $P$.* Let $j : X \to P$ be the inclusion. By part 3 of @thm:qcoh-serre $j_\ast\mathcal{F}$ is coherent, and @prop:cech-projection gives $j_\ast(\mathcal{F}(m)) \cong (j_\ast\mathcal{F})(m)$. The higher direct images of $j$ are $0$ (@prop:shfc-direct-image). So @cor:shfc-leray gives isomorphisms of $A$-modules $H^i(X, \mathcal{F}(m)) \cong H^i(P, (j_\ast\mathcal{F})(m))$. Hence we may assume $X = P$. If $n = 0$, then $P = \operatorname{Spec} A$. In this case $H^0(P, \mathcal{F})$ is a finite module, and all other groups are $0$ (@thm:cech-affine). So let $n \geq 1$.

*The sheaves $\mathcal{O}(m)$.* By @thm:cpsp-cohomology each $H^i(P, \mathcal{O}(m))$ is a free $A$-module of finite rank. For $i > 0$ it is $0$ if $m \geq -n$.

*The kernel.* Let $\mathcal{G}$ be a coherent sheaf on $P$. By @thm:qcoh-serre there are $q$ and $r$ and an exact sequence
$$ 0 \to \mathcal{K} \to \mathcal{O}(-q)^r \to \mathcal{G} \to 0 . $$ {#eq:sfin-kernel}
The sheaf $\mathcal{K}$ is coherent, because $P$ is Noetherian. The sheaf $\mathcal{O}(m)$ is invertible, so the sequence stays exact after a twist by $m$. For each $i \geq 0$ it gives the exact sequence
$$ H^i(P, \mathcal{O}(m - q))^r \to H^i(P, \mathcal{G}(m)) \to H^{i+1}(P, \mathcal{K}(m)) . $$ {#eq:sfin-descend}

*Going down.* We show two claims for all coherent $\mathcal{G}$ together, by descending induction on $i$.

- (a) For $i \geq 0$ the $A$-module $H^i(P, \mathcal{G})$ is finite.
- (b) For $i \geq 1$ there is $m_i(\mathcal{G})$ with $H^i(P, \mathcal{G}(m)) = 0$ for all $m \geq m_i(\mathcal{G})$.

The space $P$ is covered by $n + 1$ affine sets with affine intersections. By @cor:cech-bound both claims hold for $i > n$, with the value $0$ for each group. Let them hold for $i + 1$ and all coherent sheaves. Then they hold for $\mathcal{K}$. In @eq:sfin-descend with $m = 0$ the outer modules are finite. So $H^i(P, \mathcal{G})$ is an extension of a submodule of a finite module by a quotient of a finite module. Since $A$ is Noetherian, it is finite. If $i \geq 1$ and $m \geq \max(q - n, m_{i+1}(\mathcal{K}))$, then both outer groups are $0$, and so is $H^i(P, \mathcal{G}(m))$. This proves (a) and (b) for $i$.

For part 2 of the theorem take the largest of the finitely many numbers $m_1(\mathcal{F}), \dots, m_n(\mathcal{F})$.
:::

::: figure fig:sfin-induction {fig=g14-sfin-induction width=0.95}
The numbers $h^i(\mathcal{I}(m))$ for the ideal sheaf of the curve $C_6$ of Section 4.1. In the row $i = 4$ all groups are $0$. In each lower row the zeros begin at some $m$. The proof finds a bound for this place in the row $i$ from the row $i + 1$, but for another sheaf.
:::

The theorem holds for $A = 0$ too: then $X$ is empty and all groups are $0$.

The number $m_0$ depends on $\mathcal{F}$. For $n \geq 1$, $A \neq 0$ and $\mathcal{F} = \mathcal{O}(-e)$ on $\mathbb{P}^n_A$ the least $m_0$ is $e - n$ by parts 2 and 3 of @thm:cpsp-cohomology. So one $m_0$ cannot serve all coherent sheaves. Coherence is needed as well: for $\bigoplus_{e \geq 0}\mathcal{O}(-e)$ there is no $m_0$ at all.

One consequence is used often. Let $\mathcal{F} \to \mathcal{G} \to \mathcal{H}$ be an exact sequence of coherent sheaves on $X$. Then there is an $m_1$ such that
$$ H^0(X, \mathcal{F}(m)) \to H^0(X, \mathcal{G}(m)) \to H^0(X, \mathcal{H}(m)) \quad \text{is exact for all } m \geq m_1 . $$ {#eq:sfin-exact-sections}
Let $\mathcal{N}$ be the kernel of $\mathcal{G} \to \mathcal{H}$ and $\mathcal{M}$ the kernel of $\mathcal{F} \to \mathcal{N}$. The functor $H^0$ is left exact, so $H^0(\mathcal{N}(m))$ is the kernel of the second map. The cokernel of $H^0(\mathcal{F}(m)) \to H^0(\mathcal{N}(m))$ is contained in $H^1(\mathcal{M}(m))$, which is $0$ for large $m$.

## Projective morphisms

::: corollary cor:sfin-direct-image (Direct images under projective morphisms) {lean="none: the statement uses higher direct images of coherent sheaves, which this library has not stated yet"}
Let $Y$ be a locally Noetherian scheme, let $f : X \to Y$ be the composite of a closed immersion $X \to \mathbb{P}^n_Y$ and the projection, and let $\mathcal{O}_X(1)$ be the restriction of $\mathcal{O}(1)$. Let $\mathcal{F}$ be a coherent sheaf on $X$.

1. The sheaf $R^if_\ast\mathcal{F}$ is coherent for each $i \geq 0$, and it is $0$ for $i > n$.
2. If $Y$ is Noetherian, there is an $m_0$ with $R^if_\ast(\mathcal{F}(m)) = 0$ for all $i > 0$ and $m \geq m_0$.
:::

::: proof
Let $V = \operatorname{Spec} A$ be an affine open set of $Y$. Then $A$ is Noetherian, and $f^{-1}(V)$ is a closed subscheme of $\mathbb{P}^n_A$. By @thm:cech-direct-image $R^if_\ast\mathcal{F}$ is quasi-coherent with $\Gamma(V, R^if_\ast\mathcal{F}) \cong H^i(f^{-1}(V), \mathcal{F})$. This is a finite $A$-module by @thm:sfin-serre, and it is $0$ for $i > n$. So part 1 holds. If $Y$ is Noetherian, then finitely many such $V$ cover it. Each of them has a number $m_0$ for the sheaf $\mathcal{F}$ on $f^{-1}(V)$, and the largest one works for $Y$.
:::

Part 2 needs the finite cover. Let $Y$ be the disjoint union of points $Y_e = \operatorname{Spec} k$ for $e = 0, 1, 2, \dots$, let $X = \mathbb{P}^1_Y$, and let $\mathcal{F}$ be $\mathcal{O}(-e)$ over $Y_e$. Then $R^1f_\ast(\mathcal{F}(m))$ is not $0$ over $Y_e$ for $e \geq m + 2$.

## What fails without properness

A closed subscheme of $\mathbb{P}^n_k$ is proper over $k$ (@thm:prj-projective-proper). An open one need not be, and then both parts of the theorem can fail.

- On the affine line $H^0(\mathbb{A}^1_k, \mathcal{O}) = k[t]$ has infinite dimension.
- Let $U = \mathbb{A}^2_k \setminus \{0\}$, an open subset of the piece $U_0$ of $\mathbb{P}^2_k$. By @ex:cech-direct-image $H^1(U, \mathcal{O}_U)$ has the infinite basis $x^{-a}y^{-b}$ with $a, b \geq 1$. The sheaf $\mathcal{O}(1)$ is free on $U_0$, so $\mathcal{O}_U(m) \cong \mathcal{O}_U$ for all $m$. No twist removes $H^1$.

In Section 4.5 we show that properness is the right condition for part 1.

::: check chk:sfin-serre

1. Find the least $m_0$ in part 2 of @thm:sfin-serre for $\mathcal{O}(3) \oplus \mathcal{O}(-5)$ on $\mathbb{P}^2_k$ and for a skyscraper sheaf $\kappa(x)$ at a closed point $x$ of $\mathbb{P}^2_k$.
2. At which two places does the proof use that $A$ is Noetherian?
3. Let $\mathcal{F}$ be coherent on $X \subseteq \mathbb{P}^n_k$ and $i > 0$. Show that $\bigoplus_{m \geq 0} H^i(X, \mathcal{F}(m))$ has finite dimension. Is this true for the sum over all $m \in \mathbb{Z}$?
:::
