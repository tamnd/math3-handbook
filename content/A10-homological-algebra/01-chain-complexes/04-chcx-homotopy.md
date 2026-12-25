---
title: Homotopy
---

## Homotopies

Over $\mathbb{Q}$ the derivative has an inverse on forms: integrate. Let $s(x^n\,dx) = x^{n+1}/(n+1)$. Then $ds = 1$ on $\mathbb{Q}[x]\,dx$, and $sd(g) = g - g(0)$ on $\mathbb{Q}[x]$. These two formulas are one equation for all degrees, and the equation proves that only the constants survive.

::: definition def:chcx-homotopy (Homotopy)
Let $f, g\colon A \to B$ be morphisms of complexes in an additive category. A **homotopy between morphisms of complexes** from $g$ to $f$ is a family of morphisms $s^i\colon A^i \to B^{i-1}$, for all $i \in \mathbb{Z}$, with
$$ f^i - g^i = d_B^{i-1} s^i + s^{i+1} d_A^i $$ {#eq:chcx-homotopy}
for every $i$. If one exists, $f$ and $g$ are *homotopic*.
:::

::: lean def:chcx-homotopy
:::

In short, $f - g = ds + sd$. The $s^i$ need not commute with $d$. They are the diagonal arrows in @fig:chcx-homotopy.

::: figure fig:chcx-homotopy {fig=a10-chcx-homotopy width=0.95}
A homotopy. The difference $f^i - g^i$ is the sum of the two paths from $A^i$ to $B^i$ through a diagonal arrow: first $s^i$ and then $d$, or first $d$ and then $s^{i+1}$.
:::

::: proposition prop:chcx-homotopy-cohomology (Homotopic morphisms agree on cohomology)
Let $\mathcal{A}$ be abelian, and let $f, g\colon A \to B$ be homotopic. Then $H^i(f) = H^i(g)$ for every $i$.
:::

::: lean prop:chcx-homotopy-cohomology
:::

The reason is that $sd$ is $0$ on a cocycle, and $ds$ ends in the coboundaries. @exr:chcx-homotopy-cohomology asks for the proof.

::: proposition prop:chcx-homotopy-ideal (Homotopy and composition)
Homotopy is an equivalence relation on $\operatorname{Hom}_{\mathsf{Ch}(\mathcal{A})}(A, B)$. If $f, g\colon A \to B$ are homotopic by $s$, then $hfe$ and $hge$ are homotopic by $hse$, for all morphisms of complexes $e\colon A' \to A$ and $h\colon B \to B'$. The morphisms that are homotopic to $0$ form a subgroup.
:::

::: proof
If $f - g = ds + sd$ and $g - g' = ds' + s'd$, then $g - f = d(-s) + (-s)d$ and $f - g' = d(s + s') + (s + s')d$. Also $f - f = d0 + 0d$. Since $h$ and $e$ commute with $d$, $h(ds + sd)e = d(hse) + (hse)d$. The morphisms $ds + sd$ are closed under differences.
:::

::: lean prop:chcx-homotopy-ideal
:::

## The homotopy category

::: definition def:chcx-homotopy-category (Homotopy category)
The **homotopy category of complexes** $\mathsf{K}(\mathcal{A})$ has the complexes in $\mathcal{A}$ as objects, and $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(A, B)$ is the group $\operatorname{Hom}_{\mathsf{Ch}(\mathcal{A})}(A, B)$ modulo the morphisms homotopic to $0$. A morphism of complexes is a *homotopy equivalence* when it is an isomorphism in $\mathsf{K}(\mathcal{A})$. A complex $C$ is a **contractible complex** when $1_C$ is homotopic to $0$.
:::

::: lean def:chcx-homotopy-category
:::

Composition is well defined by @prop:chcx-homotopy-ideal, and $\mathsf{K}(\mathcal{A})$ is an additive category with the biproducts of $\mathsf{Ch}(\mathcal{A})$. So $f\colon A \to B$ is a homotopy equivalence when there is a $g\colon B \to A$ such that $gf$ and $fg$ are homotopic to the identities. A complex is contractible exactly when it is isomorphic to $0$ in $\mathsf{K}(\mathcal{A})$. By @prop:chcx-homotopy-cohomology the cohomology is a functor on $\mathsf{K}(\mathcal{A})$. For $\mathsf{Ch}^+$, $\mathsf{Ch}^-$ and $\mathsf{Ch}^b$ we get the full subcategories $\mathsf{K}^+(\mathcal{A})$, $\mathsf{K}^-(\mathcal{A})$ and $\mathsf{K}^b(\mathcal{A})$.

::: example ex:chcx-contractions (Two equivalences and a class of order two)
1. Let $C$ be the derivative over $\mathbb{Q}$, and let $\mathbb{Q}$ be the complex with one term in degree $0$. Let $i\colon \mathbb{Q} \to C$ be the inclusion of the constants and $q\colon C \to \mathbb{Q}$ the value at $0$. Then $qi = 1$ and $1 - iq = ds + sd$, with $s$ the integration above. So $C$ and $\mathbb{Q}$ are isomorphic in $\mathsf{K}$.
2. Let $C$ be the triangle (@eq:exsq-triangle), and let $g\colon C \to C$ send every vertex to $v_0$, and the edges and the face to $0$. Put $s(v_1) = e_{01}$, $s(v_2) = e_{02}$, $s(e_{12}) = f$, and $s = 0$ on the other basis elements. Then $1 - g = ds + sd$. For instance, on $e_{12}$ the right side is $d(f) + s(v_2 - v_1) = (e_{12} - e_{02} + e_{01}) + e_{02} - e_{01} = e_{12}$. The homotopy pulls the triangle along its edges to the vertex $v_0$.
3. Let $C$ be $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $0$ and $1$. A morphism $C \to C$ is a pair of integers $(a, b)$ with $2a = 2b$, so it is one integer $a$. A homotopy is one integer $s\colon C^1 \to C^0$, and $ds + sd = 2s$ in both degrees. So $\operatorname{Hom}_{\mathsf{K}(\mathsf{Ab})}(C, C) = \mathbb{Z}/2$.
:::

An additive functor $F\colon \mathcal{A} \to \mathcal{B}$ applies to a complex term by term. It turns @eq:chcx-homotopy into the same equation for $F(s)$.

::: proposition prop:chcx-additive-homotopy (Additive functors keep homotopies)
Let $F\colon \mathcal{A} \to \mathcal{B}$ be additive. If $f$ and $g$ are homotopic by $s$, then $F(f)$ and $F(g)$ are homotopic by $F(s)$. So $F$ induces a functor $\mathsf{K}(\mathcal{A}) \to \mathsf{K}(\mathcal{B})$. It keeps homotopy equivalences and contractible complexes.
:::

::: proof
An additive functor keeps sums and composites, so $F(f) - F(g) = dF(s) + F(s)d$.
:::

::: lean prop:chcx-additive-homotopy
:::

This answers the first question of @sec:chcx-opening. If a homotopy is the reason for an equality of cohomology, the equality stays after every additive functor. For example, tensoring the triangle with any abelian group $M$ gives a complex with homology $M$ in degree $0$ and $0$ elsewhere.

::: check chk:chcx-homotopy
1. In part 2 of @ex:chcx-contractions, check $1 - g = ds + sd$ on $v_1$ and on the face $f$.
2. Let $C$ be $\mathbb{Z} \xrightarrow{n} \mathbb{Z}$. What is $\operatorname{Hom}_{\mathsf{K}(\mathsf{Ab})}(C, C)$ for $n = 1$ and for $n = 0$?
3. Is a contractible complex in an abelian category acyclic?
:::
