---
title: The Koszul complex of a sequence
---

## A resolution from a tensor product

A6 resolved $k$ over $k[x, y]$ by a complex with the ranks $1, 2, 1$ (@thm:proj-koszul). The tensor product of complexes shows where it comes from, and it gives the same for $n$ variables. In this section $R$ is a commutative ring.

For $x \in R$ let $K(x)$ be the complex $R \xrightarrow{x} R$ in the degrees $-1$ and $0$. For a sequence $x_1, \dots, x_n$ in $R$ and an $R$-module $M$ put
$$ K(x_1, \dots, x_n) = K(x_1) \otimes_R \cdots \otimes_R K(x_n), \qquad H_i(x_1, \dots, x_n; M) = H_i(K(x_1, \dots, x_n) \otimes_R M) . $$ {#eq:exto-koszul}
This is the [[koszul-complex|Koszul complex]] of the sequence, and the modules on the right are its *Koszul homology* with coefficients in $M$.

Let $e_i$ be the generator of $K(x_i)$ in degree $-1$. For $S = \{i_1 < \dots < i_p\}$ let $e_S$ be the tensor product of the $e_i$ with $i \in S$ and of the generators $1$ of degree $0$ at the other places. These elements are a basis in degree $-p$. The signs of @def:chcx-tensor-complex give
$$ d(e_S) = \sum_{j=1}^p (-1)^{j-1} x_{i_j}\, e_{S \setminus \{i_j\}} . $$ {#eq:exto-koszul-d}
So the module in degree $-p$ is $\Lambda^p(R^n)$, with $e_S = e_{i_1} \wedge \dots \wedge e_{i_p}$ (@thm:talg-exterior-basis), and it is free of rank $\binom{n}{p}$ (@fig:exto-koszul). For $n = 2$ we get $d(e_{12}) = x_1e_2 - x_2e_1$, as in A6.

::: figure fig:exto-koszul {fig=a10-exto-koszul width=0.95}
The Koszul complex on two and on three elements. The vertices are the sets $S$, and an edge removes one element of $S$. The colored edges have the sign $-1$. Each square has an odd number of colored edges, so $d^2 = 0$.
:::

The first and the last homology modules are
$$ H_0(x_1, \dots, x_n; M) = M/(x_1, \dots, x_n)M, \qquad H_n(x_1, \dots, x_n; M) = \{m \in M : x_im = 0 \text{ for all } i\} . $$
Each $x_i$ acts as $0$ on all homology modules. Indeed $d(e_i \wedge u) = x_iu - e_i \wedge du$, so $e_i \wedge -$ is a homotopy from the multiplication by $x_i$ to $0$.

## Regular sequences

A sequence $x_1, \dots, x_n$ is *regular* on $M$ when for each $i$ the multiplication by $x_i$ is injective on $M/(x_1, \dots, x_{i-1})M$. For example, the variables of $R = k[x_1, \dots, x_n]$ are regular on $R$, since $R/(x_1, \dots, x_{i-1})$ is a polynomial ring in the other variables.

::: lemma lem:exto-koszul-step (One more element) {lean="none: the statement uses the Koszul complex as a resolution, which Mathlib does not have"}
Let $C$ be a complex of $R$-modules and $y \in R$. For every $i$ there is an exact sequence
$$ 0 \to H_i(C)/yH_i(C) \to H_i(K(y) \otimes_R C) \to \{h \in H_{i-1}(C) : yh = 0\} \to 0 . $$ {#eq:exto-koszul-step}
:::

::: proof
The degree $0$ of $K(y)$ is a subcomplex. So $C$ is a subcomplex of $K(y) \otimes_R C$, and the quotient is $C[1]$. Let $c \in C$ be a cycle, and let $e$ be the generator of $K(y)$ in degree $-1$. The element $e \otimes c$ lifts $c$, and $d(e \otimes c) = yc$. So the connecting map $H_{i-1}(C) \to H_{i-1}(C)$ is the multiplication by $y$ (@prop:lexh-delta-formula). The long exact sequence gives the claim.
:::

::: theorem thm:exto-koszul-regular (Koszul complex of a regular sequence) {lean="none: the proof needs the exactness of the Koszul complex of a regular sequence, which Mathlib does not have"}
Let $x_1, \dots, x_n$ be regular on $M$. Then $H_i(x_1, \dots, x_n; M) = 0$ for $i > 0$. For $M = R$ the complex $K(x_1, \dots, x_n)$ is a free resolution of $R/(x_1, \dots, x_n)$.
:::

::: proof
We use induction on $n$. For $n = 0$ the complex is $M$ in degree $0$. Let $C = K(x_1, \dots, x_{n-1}) \otimes_R M$. The order of the factors does not matter, up to isomorphism (@exr:chcx-swap), so $K(x_1, \dots, x_n) \otimes_R M \cong K(x_n) \otimes_R C$. By induction $H_i(C) = 0$ for $i > 0$ and $H_0(C) = M/(x_1, \dots, x_{n-1})M$. In @eq:exto-koszul-step both outer terms are $0$ for $i \geq 2$. For $i = 1$ the left term is $0$, and the right term is the kernel of $x_n$ on $H_0(C)$, which is $0$.
:::

The Koszul complex does not see the order of the sequence, but the condition of regularity does. So the converse of the theorem is false in general (@exr:exto-order).

::: corollary cor:exto-koszul-tor (Tor and Ext of the field over the polynomial ring) {lean="none: the statement uses the Koszul complex as a resolution, which Mathlib does not have"}
Let $k$ be a field and $S = k[x_1, \dots, x_n]$, and let the variables act on $k$ as $0$.

1. $\operatorname{Tor}_i^S(k, M) \cong H_i(x_1, \dots, x_n; M)$ for every $S$-module $M$, and this is $0$ for $i > n$.
2. $\operatorname{Tor}_i^S(k, k) \cong \Lambda^i(k^n)$, and $\operatorname{Ext}_S^i(k, k)$ has the dimension $\binom{n}{i}$ over $k$.
3. $\operatorname{pd}_S k = n$.
:::

::: proof
The complex $K = K(x_1, \dots, x_n)$ is a free resolution of $k = S/(x_1, \dots, x_n)$ of length $n$. So $\operatorname{Tor}_i^S(k, M) = H_i(K \otimes_S M)$. For $M = k$ the differentials of $K \otimes_S k$ and of $\operatorname{Hom}(K, k)$ are $0$, because their matrices have the entries $\pm x_i$ and $0$. The dimensions are those of the terms. Since $\operatorname{Ext}_S^n(k, k) \neq 0$, the length $n$ is minimal (@prop:exto-dimension).
:::

For $n = 2$ the dimensions of $\operatorname{Tor}_i^S(k, k)$ are $1, 2, 1$.

::: check chk:exto-koszul
1. Write the Koszul complex on $(a, b, c)$ with the three matrices.
2. Find $H_i(2; \mathbb{Z}/4)$ for all $i$. Is $2$ regular on $\mathbb{Z}/4$?
3. Let the ideal $(x_1, \dots, x_n)$ be all of $R$. Show that the Koszul homology is $0$ in every degree.
:::
