---
title: Change of rings
---

## Two rings

Let $f\colon R \to S$ be a homomorphism of rings. Each $S$-module is an $R$-module. We compare $\operatorname{Tor}^R$ and $\operatorname{Tor}^S$. The ring $S$ is an $R$-module on both sides. So for a right $R$-module $A$ the groups $\operatorname{Tor}_q^R(A, S)$ are right $S$-modules, and for a left $R$-module $B$ the groups $\operatorname{Ext}_R^q(S, B)$ are left $S$-modules. For $q = 0$ these are $A \otimes_R S$ and $\operatorname{Hom}_R(S, B)$, with $(sh)(t) = h(ts)$.

::: theorem thm:dbcx-change-rings (Change of rings) {lean="none: the statement uses the two spectral sequences of a double complex, which Mathlib does not have"}
Let $f\colon R \to S$ be a homomorphism of rings. There are two **change of rings spectral sequences**.

1. For a right $R$-module $A$ and a left $S$-module $B$,
$$ E^2_{p,q} = \operatorname{Tor}_p^S\big(\operatorname{Tor}_q^R(A, S), B\big) \Rightarrow \operatorname{Tor}_{p+q}^R(A, B) . $$ {#eq:dbcx-change-tor}
2. For a left $S$-module $A$ and a left $R$-module $B$,
$$ E_2^{p,q} = \operatorname{Ext}_S^p\big(A, \operatorname{Ext}_R^q(S, B)\big) \Rightarrow \operatorname{Ext}_R^{p+q}(A, B) . $$ {#eq:dbcx-change-ext}
:::

::: proof
*Part 1.* Let $P \to A$ be a projective resolution over $R$ and $Q \to B$ one over $S$. Put
$$ C_{p,q} = P_q \otimes_R Q_p = (P_q \otimes_R S) \otimes_S Q_p , $$
with $1 \otimes d_Q$ in the horizontal and $d_P \otimes 1$ in the vertical direction. In the column $p$ the complex $P \otimes_R S$ is tensored with the flat $S$-module $Q_p$. So the homology is $\operatorname{Tor}_q^R(A, S) \otimes_S Q_p$, and its homology in the horizontal direction is $\operatorname{Tor}_p^S(\operatorname{Tor}_q^R(A, S), B)$. This is $E^2$ of the first sequence.

In the row $q$ the complex $Q \to B$ is tensored over $R$ with the flat $R$-module $P_q$. So the homology is $P_q \otimes_R B$ for $p = 0$, and $0$ for $p > 0$. The second sequence has one row, and $H_n(\operatorname{Tot}(C)) \cong H_n(P \otimes_R B) = \operatorname{Tor}_n^R(A, B)$.

*Part 2.* Let $P \to A$ be a projective resolution over $S$ and $B \to I$ an injective resolution over $R$. Put
$$ C^{p,q} = \operatorname{Hom}_R(P_p, I^q) = \operatorname{Hom}_S\big(P_p, \operatorname{Hom}_R(S, I^q)\big) , $$
with the maps that $d_P$ and $d_I$ induce. The functor $\operatorname{Hom}_S(P_p, -)$ is exact, so the column $p$ has the cohomology $\operatorname{Hom}_S(P_p, \operatorname{Ext}_R^q(S, B))$. This gives $E_2$ in @eq:dbcx-change-ext. The functor $\operatorname{Hom}_R(-, I^q)$ is exact, so the row $q$ has only the cohomology $\operatorname{Hom}_R(A, I^q)$ at $p = 0$. So the limit is $H^n(\operatorname{Hom}_R(A, I)) = \operatorname{Ext}_R^n(A, B)$.
:::

If $S$ is flat as a left $R$-module, only the row $q = 0$ is left, and $\operatorname{Tor}_n^R(A, B) \cong \operatorname{Tor}_n^S(A \otimes_R S, B)$. This covers localizations, polynomial rings and group rings of subgroups. If $S$ is projective as a left $R$-module, then $\operatorname{Ext}_R^n(A, B) \cong \operatorname{Ext}_S^n(A, \operatorname{Hom}_R(S, B))$.

## The quotient by one element

Let $x \in R$ be a central element that is not a zero divisor, and $S = R/xR$. By the resolution $0 \to R \xrightarrow{x} R \to S \to 0$,
$$ \operatorname{Tor}_0^R(A, S) = A/Ax, \qquad \operatorname{Tor}_1^R(A, S) = \{a \in A : ax = 0\} , $$
and $\operatorname{Tor}_q^R(A, S) = 0$ for $q \geq 2$. If $A$ is an $S$-module, then both groups are $A$.

::: corollary cor:dbcx-quotient (Two rows) {lean="none: the statement uses the two spectral sequences of a double complex, which Mathlib does not have"}
Let $x$ be a central element of $R$ that is not a zero divisor, and $S = R/xR$. For $S$-modules $A$ and $B$ there are long exact sequences
$$ \cdots \to \operatorname{Tor}_{n-1}^S(A, B) \to \operatorname{Tor}_n^R(A, B) \to \operatorname{Tor}_n^S(A, B) \xrightarrow{d^2} \operatorname{Tor}_{n-2}^S(A, B) \to \operatorname{Tor}_{n-1}^R(A, B) \to \cdots , $$ {#eq:dbcx-quotient-tor}
$$ \cdots \to \operatorname{Ext}_S^n(A, B) \to \operatorname{Ext}_R^n(A, B) \to \operatorname{Ext}_S^{n-1}(A, B) \xrightarrow{d_2} \operatorname{Ext}_S^{n+1}(A, B) \to \operatorname{Ext}_R^{n+1}(A, B) \to \cdots . $$ {#eq:dbcx-quotient-ext}
:::

::: proof
In @eq:dbcx-change-tor only the rows $q = 0$ and $q = 1$ are nonzero, and both are $\operatorname{Tor}_p^S(A, B)$. Each class at $(n, 0)$ has $d^2$ to $(n - 2, 1)$, and there is no other differential. So $H_n = \operatorname{Tor}_n^R(A, B)$ has the submodule $\operatorname{coker}(d^2\colon E^2_{n+1,0} \to E^2_{n-1,1})$, with the quotient $\ker(d^2\colon E^2_{n,0} \to E^2_{n-2,1})$. This is @prop:spsq-two-rows in the notation of homology, and it gives @eq:dbcx-quotient-tor. For $\operatorname{Ext}$ the same resolution of $S$ gives $\operatorname{Ext}_R^0(S, B) = B$ and $\operatorname{Ext}_R^1(S, B) = B/xB = B$. The differential $d_2$ goes from $(n - 1, 1)$ to $(n + 1, 0)$.
:::

If $\operatorname{Tor}_n^R(A, B) = 0$ for all $n > m$, then $d^2$ is an isomorphism for $n > m + 1$. So the groups $\operatorname{Tor}_n^S(A, B)$ repeat with period $2$ in high degrees, also if $S$ has infinite global dimension.

::: example ex:dbcx-dual-numbers (The field over the dual numbers)
Let $R = k[x]$, $f = x^2$ and $S = k[x]/(x^2)$, with the grading in which $x$ has degree $1$. Let $A = B = k$. All resolutions can be graded, and then all maps keep the internal degree. The first map of $0 \to R(-2) \xrightarrow{f} R \to S \to 0$ shows that $\operatorname{Tor}_1^R(k, S)$ is $k$ in the internal degree $2$. So the row $1$ of the page is the row $0$ with the internal degree raised by $2$.

The groups $\operatorname{Tor}_0^R(k, k)$ and $\operatorname{Tor}_1^R(k, k)$ are $k$ in the internal degrees $0$ and $1$, and all others are $0$. The end of @eq:dbcx-quotient-tor is
$$ 0 \to \operatorname{Tor}_2^S(k, k) \xrightarrow{d^2} \operatorname{Tor}_0^S(k, k) \to \operatorname{Tor}_1^R(k, k) \to \operatorname{Tor}_1^S(k, k) \to 0 . $$
The second term is in the internal degree $2$ and the third one in the internal degree $1$, so the map between them is $0$. Hence $\operatorname{Tor}_1^S(k, k)$ is $k$ in the internal degree $1$, and $\operatorname{Tor}_2^S(k, k)$ is $k$ in the internal degree $2$. For $n \geq 3$ the map $d^2\colon \operatorname{Tor}_n^S \to \operatorname{Tor}_{n-2}^S$ is an isomorphism that lowers the internal degree by $2$. So $\operatorname{Tor}_n^S(k, k) = k$ in the internal degree $n$, for all $n \geq 0$ (@fig:dbcx-two-rows).
:::

::: figure fig:dbcx-two-rows {fig=a10-dbcx-two-rows width=0.95}
The page $E^2$ for $k[x] \to k[x]/(x^2)$ and $A = B = k$. The number at a place is the internal degree of the class. All $d^2$ are isomorphisms. The classes at $(0, 0)$ and $(1, 0)$ stay, and they are $\operatorname{Tor}_0$ and $\operatorname{Tor}_1$ over $k[x]$.
:::

::: check chk:dbcx-change-rings
1. Write down the page @eq:dbcx-change-tor for $R \to R[t]$. What does it say?
2. In @ex:dbcx-dual-numbers let $f = x^m$ with $m \geq 2$. In which internal degrees are $\operatorname{Tor}_2^S(k, k)$ and $\operatorname{Tor}_3^S(k, k)$?
3. Write the five-term sequence of @eq:dbcx-change-ext.
:::
