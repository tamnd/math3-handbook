---
title: One complex, many resolutions
---

## Four complexes for one group

Let $P$ be the complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $-1$ and $0$. Let $P'$ be $P \oplus (\mathbb{Z} \xrightarrow{1} \mathbb{Z})$ in the same degrees, and let $I$ be $\mathbb{Q}/\mathbb{Z} \xrightarrow{2} \mathbb{Q}/\mathbb{Z}$ in the degrees $0$ and $1$. The projections $P' \to P \to \mathbb{Z}/2$ and the inclusion $\mathbb{Z}/2 \to \mathbb{Q}/\mathbb{Z}$ give quasi-isomorphisms
$$ P' \to P \to \mathbb{Z}/2 \to I . $$ {#eq:dcat-four}

::: example ex:dcat-four (No morphism back)
In $\mathsf{K}(\mathsf{Ab})$ the first arrow of @eq:dcat-four has an inverse, since its kernel is contractible. The other two have none. Every homomorphism $\mathbb{Z}/2 \to \mathbb{Z}$ is $0$, so $\operatorname{Hom}(\mathbb{Z}/2, P) = 0$. Every homomorphism $\mathbb{Q}/\mathbb{Z} \to \mathbb{Z}/2$ is $0$, because $\mathbb{Q}/\mathbb{Z}$ is divisible. For the same reason $\operatorname{Hom}(I, P) = 0$. So the complexes $P$, $\mathbb{Z}/2$ and $I$ are pairwise not isomorphic in $\mathsf{K}(\mathsf{Ab})$.
:::

Still, no question of homological algebra should depend on the choice between them. The derived functors of Chapter 4 use $I$, the balance of $\operatorname{Ext}$ in Chapter 5 compares $P$ with $I$, and the answers agree. We want a category in which @eq:dcat-four consists of isomorphisms, and which changes nothing else.

## What must become equal

Let $F\colon \mathsf{Ch}(\mathcal{A}) \to \mathcal{D}$ be any functor that sends quasi-isomorphisms to isomorphisms. It cannot tell homotopic morphisms apart.

::: proposition prop:dcat-homotopy (Homotopy is forced) {lean="none: this library has it only for the functor to the derived category, not for every functor that inverts the quasi-isomorphisms"}
If $F$ sends every quasi-isomorphism to an isomorphism, then $F(f) = F(g)$ for homotopic morphisms $f, g\colon A \to B$.
:::

::: proof
Let $C$ be the complex with $C^i = A^i \oplus A^{i+1} \oplus A^i$ and
$$ d(a, a', b) = (da + a',\ -da',\ db - a') . $$ {#eq:dcat-cylinder}
Then $d^2 = 0$, because $d(da + a') - da' = 0$ and $d(db - a') + da' = 0$. The map $p(a, a', b) = a + b$ is a morphism $C \to A$. The inclusions $i_0(a) = (a, 0, 0)$ and $i_1(b) = (0, 0, b)$ are morphisms with $pi_0 = pi_1 = 1$. For $s(a, a', b) = (0, b, 0)$ we get $1 - i_0p = -(ds + sd)$. So $p$ is a homotopy equivalence, and therefore a quasi-isomorphism. So $F(i_0) = F(p)^{-1} = F(i_1)$.

Let $f - g = ds + sd$. Then $h(a, a', b) = fa + sa' + gb$ is a morphism $C \to B$, since $dfa + dsa' + dgb$ and $f(da + a') - sda' + g(db - a')$ differ by $dsa' + sda' - (f - g)a' = 0$. Now $hi_0 = f$ and $hi_1 = g$, so $F(f) = F(h)F(i_0) = F(h)F(i_1) = F(g)$.
:::

So such a functor factors through $\mathsf{K}(\mathcal{A})$, and we may begin with the homotopy category. This is a great help. In $\mathsf{K}(\mathcal{A})$ the quasi-isomorphisms admit a calculus of fractions, and in $\mathsf{Ch}(\mathcal{A})$ they do not in general.

## Cohomology is not enough

One could also try to replace a complex by its cohomology objects. This loses too much. The complexes $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$ and $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$ in the degrees $0$ and $1$ have the same cohomology, namely $\mathbb{Z}/2$ twice. Over the ring $\mathbb{Z}$ they will be isomorphic in the derived category, and over the ring $\mathbb{Z}/4$ they will not (@ex:dcat-z4-complex). So the derived category remembers how the cohomology objects are glued, and the glue depends on the ring.

::: check chk:dcat-opening
1. Give a homotopy inverse of $P' \to P$.
2. Which morphisms $\mathbb{Z}/2 \to I$ are there in $\mathsf{K}(\mathsf{Ab})$?
3. Let $X$ be an acyclic complex and let $F$ be as in @prop:dcat-homotopy, additive. What is $F(X)$?
:::
