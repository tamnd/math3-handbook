---
title: Convergence
---

## What the limit page is a page of

A decreasing *filtration* of an object $H$ of $\mathcal{A}$ is a chain of subobjects $\cdots \supseteq F^pH \supseteq F^{p+1}H \supseteq \cdots$. It is *finite* if $F^sH = H$ and $F^tH = 0$ for some $s \leq t$. The quotients $F^pH/F^{p+1}H$ are its *layers*. The cohomology of a filtered complex $C$ has such a filtration: $F^pH^n(C)$ is the image of $H^n(F^pC)$.

::: definition def:spsq-convergence (Convergence) {lean="none: Mathlib has no the convergence of a spectral sequence to a filtered limit"}
Let $H^n$, for $n \in \mathbb{Z}$, be objects with finite filtrations. A spectral sequence $E$ **converges** to $H$ if its limit page exists and there are isomorphisms
$$ E_\infty^{p,q} \cong F^pH^{p+q} / F^{p+1}H^{p+q} $$ {#eq:spsq-convergence}
for all $p$ and $q$. We write $E_a^{p,q} \Rightarrow H^{p+q}$, where $E_a$ is the first page or another page that we want to name.
:::

So the diagonal $p + q = n$ of the limit page has the layers of $H^n$. The subobject of $H^n$ is at the lower right end, and the quotient is at the upper left end. @fig:spsq-filtration shows this. For the complex of @sec:spsq-opening the diagonals $n = 0$ and $n = 1$ have one class each. The class $x_2$ at $(2, -2)$ says $F^2H^0 = H^0$, and $y_0$ at $(0, 1)$ says $F^1H^1 = 0$.

::: figure fig:spsq-filtration {fig=a10-spsq-filtration width=0.95}
One diagonal of a limit page in the first quadrant. The object at $(3, 0)$ is the subobject $F^3H^3$ of $H^3$, and each step up to the left adds one layer. The object at $(0, 3)$ is the quotient $H^3/F^1H^3$.
:::

The isomorphisms @eq:spsq-convergence belong to the data. For the definition any objects $H^n$ with finite filtrations are a limit, if their layers are isomorphic to the $E_\infty^{p,n-p}$. Useful limits come with a construction. Chapter 9 proves that the spectral sequence of a filtered complex converges to its cohomology, if the filtration is finite in each degree.

In the first quadrant $E_\infty^{p,n-p} = 0$ for $p < 0$ and for $p > n$. So $F^pH^n$ does not change below $p = 0$ or above $p = n + 1$, and
$$ H^n = F^0H^n \supseteq F^1H^n \supseteq \cdots \supseteq F^nH^n \supseteq F^{n+1}H^n = 0 . $$ {#eq:spsq-first-quadrant-filtration}
So $H^n = 0$ for $n < 0$, and $H^0 = E_\infty^{0,0}$.

## The edges

The column $p = 0$ and the row $q = 0$ bound the first quadrant. From page $2$ on, no nonzero differential arrives at the column, and none leaves the row. So $E_\infty^{0,n}$ is a subobject of $E_2^{0,n}$, and $E_\infty^{n,0}$ is a quotient of $E_2^{n,0}$.

::: proposition prop:spsq-edge (Edge morphisms) {lean="none: the statement uses the convergence of a spectral sequence to a filtered limit, which Mathlib does not have"}
Let $E_2^{p,q} \Rightarrow H^{p+q}$ be in the first quadrant. There are morphisms
$$ E_2^{n,0} \to H^n \to E_2^{0,n} . $$ {#eq:spsq-edge}
The first one has the image $F^nH^n$ and the kernel $B_\infty^{n,0}$. The second one has the kernel $F^1H^n$ and the image $Z_\infty^{0,n}$. Here $Z_\infty$ and $B_\infty$ belong to the sequence that starts with the page $E_2$.
:::

These are the **edge morphisms**. The first one is the composite of the epi $E_2^{n,0} \to E_\infty^{n,0}$ with $E_\infty^{n,0} \cong F^nH^n \subseteq H^n$. @exr:spsq-edge asks for the rest. In applications the edges are often known maps, such as a restriction or an inflation in group cohomology. Then the spectral sequence measures how far they are from being isomorphisms. In @fig:spsq-edges the differentials show which classes of the edges are lost.

::: figure fig:spsq-edges {fig=a10-spsq-edges width=0.95}
The two edges for $n = 3$. Two differentials arrive at $(3, 0)$, so $E_\infty^{3,0}$ is a quotient of $E_2^{3,0}$ and maps into $H^3$. Three differentials leave $(0, 3)$, so $E_\infty^{0,3}$ is a subobject of $E_2^{0,3}$, and $H^3$ maps onto it.
:::

If $E_2^{p,q} = 0$ for all $q > 0$, then every $H^n$ has one layer, and $E_2^{n,0} \to H^n$ is an isomorphism. The same holds for $H^n \to E_2^{0,n}$ if the column $p = 0$ is the only one.

## The comparison theorem

Let $E$ converge to $H$ and $E'$ to $H'$. A morphism $f\colon E \to E'$ and morphisms $h^n\colon H^n \to H'^n$ are *compatible* if $h^n$ maps $F^pH^n$ into $F^pH'^n$ for all $p$, and the morphisms of the layers are those that $f$ induces on the limit pages.

::: theorem thm:spsq-mapping (Comparison of spectral sequences) {lean="none: the statement uses the convergence of a spectral sequence to a filtered limit, which Mathlib does not have"}
Let $f$ and $h$ be compatible, where $E$ and $E'$ converge to $H$ and $H'$.

1. If $f_\infty$ is mono (epi) at all places of total degree $n$, then $h^n$ is mono (epi).
2. If $f_r\colon E_r \to E_r'$ is an isomorphism at all places for one $r$, then all $h^n$ are isomorphisms.
:::

::: proof
For part 1 consider the diagrams
$$ \begin{array}{ccccccccc} 0 & \to & F^{p+1}H^n & \to & F^pH^n & \to & E_\infty^{p,n-p} & \to & 0 \\ & & \downarrow & & \downarrow & & \downarrow & & \\ 0 & \to & F^{p+1}H'^n & \to & F^pH'^n & \to & E_\infty'^{p,n-p} & \to & 0 \end{array} $$ {#eq:spsq-comparison}
for all $p$. For large $p$ the objects on the left are $0$. If the left and the right morphism are mono, then so is the middle one, by the snake lemma (@thm:chcx-snake), and the same holds for epi. By induction $F^pH^n \to F^pH'^n$ is mono (epi) for all $p$, from large $p$ down to one with $F^pH^n = H^n$ and $F^pH'^n = H'^n$.

For part 2, a morphism of complexes that is an isomorphism in each degree is an isomorphism on cohomology. So $f_{r+1}$ is an isomorphism, and by induction all $f_s$ with $s \geq r$ are. In the notation of @prop:spsq-cycles-boundaries, with $a = r$, the morphism $f_r$ identifies the $Z_s$ and the $B_s$ of both sequences. So $f_\infty$ is an isomorphism, and part 1 applies.
:::

The theorem needs the morphisms $h^n$. Two spectral sequences with isomorphic pages can have different limits, as @sec:spsq-extension shows. The converse of part 2 is false: $h$ can be an isomorphism when no $f_r$ is one (@exr:spsq-limit-iso).

::: check chk:spsq-convergence
1. Let $E_2^{p,q} \Rightarrow H^{p+q}$ be in the first quadrant, with vector spaces of finite dimension. Show that $\dim H^n \leq \sum_{p+q=n} \dim E_2^{p,q}$. When is there equality for all $n$?
2. Which objects of $E_2$ determine $H^1$ up to an extension?
3. A first quadrant sequence has $H^n = 0$ for all $n > 0$. What do you know about $E_\infty$?
:::
