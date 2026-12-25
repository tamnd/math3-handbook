---
title: Shift and truncation
---

## The shift

::: definition def:chcx-shift (Shift of a complex)
Let $C$ be a complex and $n \in \mathbb{Z}$. The **shift of a complex** $C$ by $n$ is the complex $C[n]$ with
$$ C[n]^i = C^{i+n}, \qquad d_{C[n]} = (-1)^n d_C . $$ {#eq:chcx-shift}
For a morphism $f\colon A \to B$ the morphism $f[n]\colon A[n] \to B[n]$ is $f^{i+n}$ in degree $i$, without a sign.
:::

::: lean def:chcx-shift
:::

So $C[1]$ is $C$ moved one place to the left, with the opposite differential, as in @fig:chcx-shift. An object $M$ in degree $0$ becomes $M[n]$, with $M$ in degree $-n$. The sign does not change kernels and images, so
$$ H^i(C[n]) = H^{i+n}(C), \qquad H^i(f[n]) = H^{i+n}(f) . $$
The shift is an automorphism of $\mathsf{Ch}(\mathcal{A})$ with $C[n][m] = C[n+m]$. If $f - g = ds + sd$, then $f[n] - g[n]$ is $d_{B[n]}s' + s'd_{A[n]}$ with $s' = (-1)^n s$. So the shift is also an automorphism of $\mathsf{K}(\mathcal{A})$.

::: figure fig:chcx-shift {fig=a10-chcx-shift width=0.95}
A complex and its shift. The term $C^i$ stands in degree $i - 1$ in $C[1]$, and every differential has changed its sign.
:::

Without the sign we would get a complex $C'$ that is isomorphic to $C[1]$, by $(-1)^i$ in degree $i$. The sign is still the right choice. The rule of signs of @sec:chcx-hom-tensor produces it. And in Chapter 2 the complex $A[1]$ is a quotient of the cone of a morphism $A \to B$, with the differential $-d_A$.

## Truncation

We cut a complex at the degree $n$, and we want to keep its cohomology on one side. So the term at the cut must change.

::: definition def:chcx-truncation (Truncation) {lean="none: Mathlib has no the truncations of a complex"}
Let $C$ be a complex in an abelian category and $n \in \mathbb{Z}$. The **truncation of a complex** $C$ at $n$ has two forms:
$$ \tau^{\le n} C\colon \ \cdots \to C^{n-2} \to C^{n-1} \to Z^n(C) \to 0 \to \cdots $$
$$ \tau^{\ge n} C\colon \ \cdots \to 0 \to C^n/B^n(C) \to C^{n+1} \to C^{n+2} \to \cdots $$
:::

There are canonical morphisms $\tau^{\le n}C \to C \to \tau^{\ge n}C$. The first is an isomorphism on $H^i$ for $i \leq n$, and $H^i(\tau^{\le n}C) = 0$ for $i > n$. The second is an isomorphism on $H^i$ for $i \geq n$, and $H^i(\tau^{\ge n}C) = 0$ for $i < n$. @fig:chcx-truncation shows both.

::: figure fig:chcx-truncation {fig=a10-chcx-truncation width=0.95}
A complex and its truncations at $n = 1$. The colored dots mark the degrees in which the cohomology may be nonzero. In $\tau^{\le 1}C$ the last term is $Z^1$, and in $\tau^{\ge 1}C$ the first term is $C^1/B^1$. Both keep $H^1$.
:::

::: proposition prop:chcx-truncation (Truncations and the quotient) {lean="none: the statement uses the truncations of a complex, which Mathlib does not have"}
Let $C$ be a complex in an abelian category.

1. The sequence $0 \to \tau^{\le n}C \to C \to C/\tau^{\le n}C \to 0$ is exact, and the canonical morphism $C/\tau^{\le n}C \to \tau^{\ge n+1}C$ is a quasi-isomorphism.
2. If $f$ and $g$ are homotopic, so are $\tau^{\le n}f$ and $\tau^{\le n}g$, and $\tau^{\ge n}f$ and $\tau^{\ge n}g$.
3. If $H^i(C) = 0$ for every $i \neq n$, then $H^n(C)[-n] \leftarrow \tau^{\le n}C \to C$ are quasi-isomorphisms.
:::

::: proof
For part 1, the quotient $Q = C/\tau^{\le n}C$ is
$$ \cdots \to 0 \to C^n/Z^n(C) \to C^{n+1} \to C^{n+2} \to \cdots . $$
Its first differential is mono, and the image of this differential is $B^{n+1}(C)$. The morphism to $\tau^{\ge n+1}C$ is the quotient map $C^{n+1} \to C^{n+1}/B^{n+1}(C)$ in degree $n+1$ and the identity above it. So $H^n(Q) = 0$, and in the degrees $i \geq n + 1$ both complexes have the cohomology $H^i(C)$.

For part 2 let $f - g = ds + sd$. In the degrees $i \leq n$ the restrictions of the $s^i$ have values in the degrees $i - 1 \leq n - 1$, where the truncation has the full term. So they form a homotopy of the truncated morphisms. The statement for $\tau^{\ge n}$ is dual.

For part 3 the inclusion is a quasi-isomorphism, because the cohomology above $n$ is $0$. The other morphism is the quotient map $Z^n(C) \to H^n(C)$ in degree $n$.
:::

The *brutal truncations* cut without care: $\sigma^{\ge n}C$ has the terms $C^i$ for $i \geq n$ and $0$ for $i < n$, and $\sigma^{\le n}C$ has the terms $C^i$ for $i \leq n$. There is an exact sequence $0 \to \sigma^{\ge n+1}C \to C \to \sigma^{\le n}C \to 0$. They work in any additive category, but they create cohomology at the cut: $H^n(\sigma^{\ge n}C) = Z^n(C)$. They do not act on $\mathsf{K}(\mathcal{A})$ either. The complex $\mathbb{Z} \xrightarrow{1} \mathbb{Z}$ in the degrees $0$ and $1$ is contractible, and its $\sigma^{\ge 1}$ is $\mathbb{Z}[-1]$, which is not.

::: check chk:chcx-shift
1. A chain complex is read by $C^i = C_{-i}$. Which term of it stands in the chain degree $n$ of $C[1]$?
2. Compute $\tau^{\le 0}$ and $\tau^{\ge 0}$ of the complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $0$ and $1$.
3. Compute $\tau^{\le n}$ of the complex of @eq:chcx-periodic. What is its cohomology in degree $n$?
:::
