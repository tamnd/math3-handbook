---
title: Pages
---

## The definition

Let $\mathcal{A}$ be an abelian category. A family of objects $E^{p,q}$ of $\mathcal{A}$ with $p, q \in \mathbb{Z}$ is a *bigraded object*, and $p + q$ is the *total degree* of the place $(p, q)$.

::: definition def:spsq-spectral-sequence (Spectral sequence)
A **spectral sequence** in $\mathcal{A}$ that starts at $a \geq 0$ consists of the following data for each integer $r \geq a$:

1. a bigraded object $E_r$, the **page** $r$ of the spectral sequence;
2. morphisms
$$ d_r\colon E_r^{p,q} \to E_r^{p+r,\,q-r+1} $$ {#eq:spsq-bidegree}
for all $p$ and $q$, with $d_rd_r = 0$;
3. isomorphisms from the cohomology of $E_r$ to $E_{r+1}$, that is,
$$ E_{r+1}^{p,q} \cong \ker\left( d_r\colon E_r^{p,q} \to E_r^{p+r,\,q-r+1} \right) \big/ \operatorname{im}\left( d_r\colon E_r^{p-r,\,q+r-1} \to E_r^{p,q} \right) . $$ {#eq:spsq-next-page}

A *morphism* $f\colon E \to E'$ of spectral sequences is a family of morphisms $f_r\colon E_r^{p,q} \to E_r'^{p,q}$ that commute with the $d_r$, such that $f_{r+1}$ is the morphism that $f_r$ induces on cohomology.
:::

::: lean def:spsq-spectral-sequence
:::

So $d_r$ goes $r$ steps to the right and $r - 1$ steps down, and it raises the total degree by $1$. @fig:spsq-arrows shows the first four pages. A page with its differential determines the next page, but not the next differential. The differentials are new information on each page, and they are the difficult part. The isomorphisms in part 3 belong to the data, and we use them as equalities.

::: figure fig:spsq-arrows {fig=a10-spsq-arrows width=0.95}
The differentials $d_1$, $d_2$, $d_3$ and $d_4$ that leave one place. The gray lines join the places of the same total degree. Each arrow ends on the next line.
:::

Many sequences start at $a = 1$ or $a = 2$. For homology one writes the pages as $E^r_{p,q} = E_r^{-p,-q}$. Then the differential is $d^r\colon E^r_{p,q} \to E^r_{p-r,\,q+r-1}$. It goes to the left and up, and it lowers the total degree by $1$. Each statement below has a version for homology.

## Cycles and boundaries that live long

The definition replaces $E_r$ again and again by a subquotient. All of these subquotients can be seen inside the first page.

::: proposition prop:spsq-cycles-boundaries (All pages inside the first one) {lean="none: the proof is long and is left to a later pass"}
At each place $(p, q)$ there are subobjects
$$ 0 = B_a \subseteq B_{a+1} \subseteq B_{a+2} \subseteq \cdots \subseteq Z_{a+2} \subseteq Z_{a+1} \subseteq Z_a = E_a^{p,q} $$ {#eq:spsq-chain}
with $E_r^{p,q} = Z_r^{p,q}/B_r^{p,q}$ for all $r \geq a$. The differential $d_r$ induces an isomorphism
$$ Z_r^{p,q}/Z_{r+1}^{p,q} \cong B_{r+1}^{p+r,\,q-r+1}/B_r^{p+r,\,q-r+1} . $$ {#eq:spsq-exchange}
:::

::: proof
Put $Z_a = E_a$ and $B_a = 0$. Suppose that $E_r = Z_r/B_r$ at all places. The subobjects of $Z_r/B_r$ correspond to the subobjects of $Z_r$ that contain $B_r$. Let $Z_{r+1}$ correspond to $\ker d_r$, and let $B_{r+1}$ correspond to the image of the $d_r$ that arrives at the place. Since $d_rd_r = 0$, we have $B_r \subseteq B_{r+1} \subseteq Z_{r+1} \subseteq Z_r$. By @eq:spsq-next-page, $E_{r+1}$ is $\ker d_r/\operatorname{im} d_r = Z_{r+1}/B_{r+1}$. The quotient of $E_r^{p,q}$ by $\ker d_r$ is $Z_r/Z_{r+1}$, and it is isomorphic to the image of $d_r$ at the target, which is $B_{r+1}/B_r$.
:::

An element of $Z_r$ *lives to page $r$*. It is a cocycle for all differentials before $d_r$. By @eq:spsq-exchange each loss of cocycles at one place is a gain of coboundaries at another one, as in @fig:spsq-shrinking.

::: figure fig:spsq-shrinking {fig=a10-spsq-shrinking width=0.95}
The object $E_a$ at one place. From above the cocycles $Z_r$ shrink, and from below the coboundaries $B_r$ grow. Page $r$ is the part between them, and the limit page is what is never removed.
:::

## The limit page

Suppose that at the place $(p, q)$ all differentials $d_r$ that leave or arrive are $0$ from some page $r_0$ on, where $r_0$ may depend on the place. Then $E_{r_0}^{p,q} = E_{r_0+1}^{p,q} = \cdots$, and we call this object $E_\infty^{p,q}$. If this holds at each place, then the $E_\infty^{p,q}$ form the *limit page* $E_\infty$. In a category of modules a limit page exists in all cases. It is $Z_\infty/B_\infty$ with $Z_\infty = \bigcap_r Z_r$ and $B_\infty = \bigcup_r B_r$, and it agrees with the first definition where both apply.

A *first quadrant* spectral sequence has $E_a^{p,q} = 0$ for $p < 0$ and for $q < 0$. Then this holds on all pages.

::: proposition prop:spsq-first-quadrant (The limit in the first quadrant) {lean="none: the statement uses the convergence of a spectral sequence to a filtered limit, which Mathlib does not have"}
In a first quadrant spectral sequence $E_\infty^{p,q} = E_r^{p,q}$ for all $r \geq a$ with $r > \max(p, q + 1)$.
:::

::: proof
The differential $d_r$ from $(p, q)$ ends in the row $q - r + 1$, and this is negative for $r > q + 1$. The one that arrives at $(p, q)$ starts in the column $p - r$, and this is negative for $r > p$. So both are $0$ for all $r > \max(p, q + 1)$.
:::

For $a = 2$ this gives $E_\infty^{1,0} = E_2^{1,0}$ and $E_\infty^{0,1} = E_3^{0,1}$, for example. A spectral sequence *collapses* at page $s$ if $d_r = 0$ for all $r \geq s$. Then $E_\infty = E_s$. In many cases the form of a page forces this. If all nonzero places of $E_s$ have an even total degree, for instance, then each $d_r$ with $r \geq s$ starts or ends at $0$.

::: example ex:spsq-pages (The pages of the opening complex)
The rounds of @sec:spsq-opening are the pages $E_0$, $E_1$, $E_2$ and $E_3$ of a spectral sequence. Page $0$ consists of the layers, and $d_0$ is the differential inside a layer. The other pages have these dimensions.

| Place $(p, q)$ | $(0, 0)$ | $(0, 1)$ | $(1, 0)$ | $(2, -2)$ | $(2, -1)$ |
| --- | --- | --- | --- | --- | --- |
| Classes in $E_1$ | $x_0, x_0'$ | $y_0$ | $y_1'$ | $x_2$ | $y_2$ |
| $\dim E_1$ | $2$ | $1$ | $1$ | $1$ | $1$ |
| $\dim E_2$ | $1$ | $1$ | $0$ | $1$ | $1$ |
| $\dim E_3$ | $0$ | $1$ | $0$ | $1$ | $0$ |

Here $d_1\colon E_1^{0,0} \to E_1^{1,0}$ sends $x_0'$ to $y_1'$ and $x_0$ to $0$. The differential $d_2\colon E_2^{0,0} \to E_2^{2,-1}$ sends $x_0$ to $y_2$. From page $3$ on all differentials are $0$, since they would raise $p$ by at least $3$. So $E_\infty = E_3$. In @eq:spsq-chain with $a = 1$, the cocycles at $(0, 0)$ have $\dim Z_1 = 2$, $\dim Z_2 = 1$ and $Z_3 = 0$. At $(2, -1)$ the coboundaries have $B_1 = B_2 = 0$ and $\dim B_3 = 1$.
:::

::: check chk:spsq-pages
1. In a first quadrant sequence that starts at $a = 2$, list the differentials that can arrive at the place $(4, 0)$, with their sources.
2. A spectral sequence of vector spaces starts at $a = 2$, and $E_2^{0,1}$ and $E_2^{2,0}$ have dimension $1$. All other places are $0$. What are the possible limit pages?
3. Why does $E_{r+1} \cong E_r$ at all places, for finite dimensional vector spaces, imply $d_r = 0$?
:::
