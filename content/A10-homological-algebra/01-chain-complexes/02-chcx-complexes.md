---
title: Complexes in an abelian category
---

## The category of complexes

In this book $\mathcal{A}$ is an abelian category, for instance the left modules over a ring. The first definition needs less.

::: definition def:chcx-complex (Complex and morphism of complexes)
Let $\mathcal{A}$ be an [[additive-category|additive category]]. A **cochain complex** $C$ in $\mathcal{A}$ is a family of objects $C^i$ and morphisms $d^i\colon C^i \to C^{i+1}$, for all $i \in \mathbb{Z}$, such that $d^{i+1} d^i = 0$ for every $i$. The $d^i$ are the *differentials*. A **morphism of complexes** $f\colon A \to B$ is a family of morphisms $f^i\colon A^i \to B^i$ with $f^{i+1} d_A^i = d_B^i f^i$ for every $i$. The complexes in $\mathcal{A}$ and their morphisms form a category $\mathsf{Ch}(\mathcal{A})$.
:::

::: lean def:chcx-complex
:::

We write $d$ for every differential, and then the two conditions read $d^2 = 0$ and $fd = df$. We write $C^\bullet$ for $C$ when the degrees matter. The differential raises the degree by $1$. A chain complex, as in A6, has $d_i\colon C_i \to C_{i-1}$ and lowers it. We read it as a cochain complex by the rule
$$ C^i = C_{-i} . $$ {#eq:chcx-index}
So the filled triangle has its face in degree $-2$, its edges in degree $-1$ and its vertices in degree $0$. From here on, a *complex* is a cochain complex.

A complex is *bounded below* when $C^i = 0$ for all small enough $i$, *bounded above* when $C^i = 0$ for all large enough $i$, and *bounded* when both hold. The full subcategories are $\mathsf{Ch}^+(\mathcal{A})$, $\mathsf{Ch}^-(\mathcal{A})$ and $\mathsf{Ch}^b(\mathcal{A})$. An object $M$ of $\mathcal{A}$ is also a complex, with $M$ in degree $0$ and $0$ in all other degrees.

## Cohomology

::: definition def:chcx-cohomology (Cohomology of a complex)
Let $C$ be a complex in an abelian category. The *cocycles* and the *coboundaries* of degree $i$ are the subobjects
$$ Z^i(C) = \ker d^i, \qquad B^i(C) = \operatorname{im} d^{i-1} $$
of $C^i$. Since $d^i d^{i-1} = 0$, $B^i(C) \subseteq Z^i(C)$. The *cohomology* of $C$ in degree $i$ is $H^i(C) = Z^i(C)/B^i(C)$. The complex $C$ is an **acyclic complex** when $H^i(C) = 0$ for every $i$.
:::

::: lean def:chcx-cohomology
:::

So $C$ is acyclic exactly when it is an exact sequence. For a chain complex, $H_i(C) = H^{-i}(C)$. A morphism $f\colon A \to B$ sends $Z^i(A)$ into $Z^i(B)$ and $B^i(A)$ into $B^i(B)$, so it induces $H^i(f)\colon H^i(A) \to H^i(B)$, and $H^i$ is an additive functor $\mathsf{Ch}(\mathcal{A}) \to \mathcal{A}$. @fig:chcx-anatomy shows how the parts lie in one another. They are joined by the short exact sequences
$$ 0 \to Z^i(C) \to C^i \to B^{i+1}(C) \to 0, \qquad 0 \to B^i(C) \to Z^i(C) \to H^i(C) \to 0 . $$ {#eq:chcx-two-sequences}

::: figure fig:chcx-anatomy {fig=a10-chcx-anatomy width=0.95}
Three terms of a complex. Each bar is an object $C^i$. The coboundaries $B^i$ lie inside the cocycles $Z^i$, and the colored part between them is the cohomology $H^i$. The differential kills $Z^i$ and sends the rest of $C^i$ onto $B^{i+1}$.
:::

The cohomology is also a kernel. The differential induces a morphism $C^i/B^i(C) \to Z^{i+1}(C)$, and the sequence
$$ 0 \to H^i(C) \to C^i/B^i(C) \to Z^{i+1}(C) \to H^{i+1}(C) \to 0 $$ {#eq:chcx-four-term}
is exact. The kernel of the middle morphism is $Z^i(C)/B^i(C)$, its image is $B^{i+1}(C)$, and its cokernel is $Z^{i+1}(C)/B^{i+1}(C)$. In the opposite category kernels and cokernels change places. So $H^i(C)$ is the same object whether we compute it in $\mathcal{A}$ or in $\mathcal{A}^{\mathrm{op}}$, and every statement about cohomology has a dual.

::: example ex:chcx-small (A complex of three terms)
Let $C$ be $0 \to \mathbb{Z} \to \mathbb{Z}^2 \to \mathbb{Z} \to 0$ in the degrees $0, 1, 2$, with $d(n) = (2n, 2n)$ and $d(u, v) = 3u - 3v$. Then $d^2 = 0$. $Z^0 = 0$, so $H^0 = 0$. $Z^1$ consists of the $(u, u)$ and $B^1$ of the $(2n, 2n)$, so $H^1 \cong \mathbb{Z}/2$. In degree $2$, $H^2 = \mathbb{Z}/3$.
:::

## Kernels and exactness in each degree

::: proposition prop:chcx-abelian (Complexes form an abelian category)
Let $\mathcal{A}$ be abelian. Then $\mathsf{Ch}(\mathcal{A})$ is abelian. Kernels, cokernels and biproducts are taken in each degree. A sequence $A \to B \to C$ of complexes is exact exactly when $A^i \to B^i \to C^i$ is exact for every $i$.
:::

::: proof
Morphisms are added in each degree, and the biproduct has the terms $A^i \oplus B^i$. Let $f\colon A \to B$ be a morphism, and let $k^i\colon K^i \to A^i$ be a kernel of $f^i$. Then $f^{i+1} d k^i = d f^i k^i = 0$, so there is a unique $d_K\colon K^i \to K^{i+1}$ with $k^{i+1} d_K = d k^i$. Since $k\, d_K d_K = d^2 k = 0$ and $k$ is mono in each degree, $K$ is a complex. A morphism $h\colon X \to A$ with $fh = 0$ factors in each degree through one $u^i\colon X^i \to K^i$. The $u^i$ commute with the differentials, because $k$ is mono. So $K$ is a kernel of $f$. The dual argument gives cokernels.

If $f$ is mono in $\mathsf{Ch}(\mathcal{A})$, its kernel is $0$, so each $f^i$ is mono, and $f^i$ is the kernel of its cokernel. Since both are taken in each degree, $f$ is the kernel of its cokernel. The dual holds for an epi. So $\mathsf{Ch}(\mathcal{A})$ is abelian. Images are kernels of cokernels, so they are taken in each degree too, and exactness compares an image with a kernel.
:::

::: lean prop:chcx-abelian
:::

## Euler characteristic and computation

Some numbers do not need the cohomology itself. Let $\lambda$ assign to each object of $\mathcal{A}$ an element of an abelian group, such that $\lambda(M) = \lambda(M') + \lambda(M'')$ for every short exact sequence $0 \to M' \to M \to M'' \to 0$. Examples are the dimension on finite dimensional vector spaces, and the rank on finitely generated abelian groups.

::: proposition prop:chcx-euler (Euler characteristic) {lean="none: the statement uses the Euler characteristic of a complex, which Mathlib does not have"}
Let $C$ be a bounded complex. Then $\sum_i (-1)^i \lambda(C^i) = \sum_i (-1)^i \lambda(H^i(C))$.
:::

::: proof
By @eq:chcx-two-sequences, $\lambda(C^i) = \lambda(B^i) + \lambda(H^i) + \lambda(B^{i+1})$. In the alternating sum each $\lambda(B^i)$ occurs once with the sign $(-1)^i$ and once with the sign $(-1)^{i-1}$. These terms cancel.
:::

For the triangle this reads $3 - 3 + 1 = 1$. For integer matrices, @prop:exsq-homology-smith of A6 becomes this algorithm.

::: algorithm alg:chcx-cohomology (Cohomology of a complex of free groups)
Input: a bounded complex with $C^i = \mathbb{Z}^{n_i}$ and integer matrices $d^i$. Output: the groups $H^i(C)$.

1. For each $i$ find the rank $r_i$ and the nonzero diagonal entries $s_1, \dots, s_{r_i}$ of the Smith normal form of $d^i$.
2. Return $H^{i+1}(C) = \mathbb{Z}^{\,n_{i+1} - r_{i+1} - r_i} \oplus \mathbb{Z}/s_1 \oplus \cdots \oplus \mathbb{Z}/s_{r_i}$ for each $i$.
:::

```go file=examples/A10/chcx/chcx.go region=cohomology
h := make(map[int]Group)
rank, torsion := 0, []int64(nil) // of the differential into degree i
for i := c.Low; i <= c.High(); i++ {
    r, t := smithData(c.D(i))
    h[i] = Group{Rank: c.Dim(i) - r - rank, Torsion: torsion}
    rank, torsion = r, t
}
```

::: check chk:chcx-complexes
1. A chain complex has $C_2 = \mathbb{Z}$, $C_1 = \mathbb{Z}^2$ and $C_0 = \mathbb{Z}$. In which degrees do these groups lie when we read it as a cochain complex?
2. A complex of vector spaces has the terms $k^2 \to k^5 \to k^2$ in the degrees $0, 1, 2$, and $H^0 = H^2 = 0$. What is the dimension of $H^1$?
3. Why is $H^i(C)$ a quotient of $Z^i(C)$ and a subobject of $C^i/B^i(C)$?
:::
