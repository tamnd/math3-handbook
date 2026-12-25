---
title: Exercises
---

::: exercise exr:spsq-target {level=1}
1. Where does $d_3$ from the place $(2, 5)$ end?
2. Which differential goes from $(0, 4)$ to $(4, 1)$?
3. In homology, where does $d^3$ from the place $(5, 3)$ end?
:::

::: exercise exr:spsq-one-row {level=1}
Let $E_2^{p,q} \Rightarrow H^{p+q}$, and let $E_2^{p,q} = 0$ for all $q \neq b$. Show that $H^n \cong E_2^{n-b,b}$ for all $n$.
:::

::: exercise exr:spsq-last-page {level=1}
Let $E$ be a first quadrant spectral sequence that starts at $a = 2$. On which page is the last differential that can arrive at $(3, 0)$, and where does it start? From which page on is the object at $(3, 0)$ equal to $E_\infty^{3,0}$?
:::

::: exercise exr:spsq-checkerboard {level=1}
Let $E_2^{p,q} \Rightarrow H^{p+q}$ be a first quadrant spectral sequence with $E_2^{p,q} = 0$ whenever $p$ or $q$ is odd. Show that it collapses at page $2$. For vector spaces, express $\dim H^n$ by page $2$.
:::

::: exercise exr:spsq-edge {level=2}
Prove @prop:spsq-edge.
:::

::: exercise exr:spsq-two-columns {level=2}
Prove @prop:spsq-two-columns. Why is the sequence not of this form when the two columns are $0$ and $2$?
:::

::: exercise exr:spsq-euler {level=2}
1. Prove @eq:spsq-euler.
2. Let $A^p$ and $B^q$ be vector spaces that are $0$ for almost all indices, all of finite dimension, and let $E_2^{p,q} = A^p \otimes B^q$. Show that the Euler characteristic of the limit is the product of those of $A$ and $B$.
:::

::: exercise exr:spsq-homology-five {level=2}
Let $E^2_{p,q} \Rightarrow H_{p+q}$ be a first quadrant spectral sequence in homology. Here $H_n$ has an increasing filtration $0 = F_{-1}H_n \subseteq F_0H_n \subseteq \cdots \subseteq F_nH_n = H_n$ with $E^\infty_{p,q} \cong F_pH_{p+q}/F_{p-1}H_{p+q}$. Show that
$$ H_2 \to E^2_{2,0} \xrightarrow{\ d^2\ } E^2_{0,1} \to H_1 \to E^2_{1,0} \to 0 $$
is exact.
:::

::: exercise exr:spsq-injective-couple {level=2}
1. In an exact couple let $i$ be injective. Show that all $d_r$ are $0$ and that $E_r = E \cong D/iD$ for all $r$.
2. Find all pages for $D = K[t]$ with $i$ the multiplication by $t^2$.
3. What holds when $i$ is surjective?
:::

::: exercise exr:spsq-order {level=2}
Let $E_2^{p,q} \Rightarrow H^{p+q}$ be a first quadrant spectral sequence of finite abelian groups.

1. Show that $\lvert H^n \rvert$ divides the product of the orders of the $E_2^{p,q}$ with $p + q = n$.
2. Let $E_2^{0,1} = \mathbb{Z}/4$, $E_2^{1,0} = \mathbb{Z}/3$, $E_2^{2,0} = \mathbb{Z}/2$, and let all other places be $0$. Find all possible $H^1$ and $H^2$.
:::

::: exercise exr:spsq-one-step {level=3}
Prove @prop:spsq-explicit by induction on $r$. Show also that $j_r(i^{r-1}x) = [jx]$ and $k_r[e] = ke$.
:::

::: exercise exr:spsq-limit-iso {level=3}
Let $f\colon E \to E'$ and $h\colon H \to H'$ be compatible, where $E$ and $E'$ converge.

1. Give an example over a field in which all $h^n$ are isomorphisms, but no $f_r$ is an isomorphism. (Hint: take $E = 0$.)
2. Give an example in which $h$ is an isomorphism and $f_\infty$ is not.
3. Suppose that all $h^n$ are isomorphisms and that $f_\infty$ is epi at all places. Show that $f_\infty$ is an isomorphism.
:::

::: exercise exr:spsq-seven-term {level=3}
Let $E_2^{p,q} \Rightarrow H^{p+q}$ be in the first quadrant, and let $N$ be the kernel of the edge morphism $H^2 \to E_2^{0,2}$. Show that the sequence
$$ 0 \to E_2^{1,0} \to H^1 \to E_2^{0,1} \xrightarrow{d_2} E_2^{2,0} \to N \to E_2^{1,1} \xrightarrow{d_2} E_2^{3,0} $$
is exact.
:::

::: exercise exr:spsq-bockstein-torsion {level=3}
In the couple of @ex:spsq-bockstein let all $H^n(C)$ be finitely generated. For $s \geq 1$ let $c_s^n$ be the number of summands $\mathbb{Z}/\ell^s$ in the decomposition of $H^n(C)$ into cyclic groups of prime power or infinite order.

1. Show that $E_r$ in degree $n$ has the dimension $\operatorname{rank} H^n(C) + \sum_{s \geq r} (c_s^n + c_s^{n+1})$ over $\mathbb{F}_\ell$. (Hint: use @eq:spsq-explicit, first on $\operatorname{im} j$ and then on $\operatorname{im} k$.)
2. Find the rank of $d_r$ from degree $n$ to degree $n + 1$.
3. Which information on $H(C)$ do all the pages contain together?
:::

::: exercise exr:spsq-realize {level=4 source=weibel1994}
Project. For which families of dimensions $e_2(p, q)$ and $e_\infty(p, q)$ in the first quadrant is there a convergent spectral sequence of finite dimensional vector spaces with these pages $2$ and $\infty$?

1. Show that this holds exactly when $e_2 - e_\infty$ is a sum of pairs. A pair has the value $1$ at a place $(p, q)$ and at $(p + r, q - r + 1)$ for some $r \geq 2$, and $0$ elsewhere.
2. Give an example with $e_\infty = 0$ in which the Euler characteristic of $e_2$ is $0$, but there is no such spectral sequence.
3. Now take finitely generated abelian groups. Let only $E_2^{0,1}$ and $E_2^{2,0}$ be nonzero. Which pairs $(H^1, H^2)$ occur? Then add $E_2^{1,0}$.
:::

::: exercise exr:spsq-conditional {level=4 source=boardman1999}
Let $C = F^0C \supseteq F^1C \supseteq \cdots$ be a filtered complex with infinitely many steps. Boardman says that its spectral sequence *converges conditionally* to $H(C)$ if $\lim_p H^n(F^pC) = 0$ and $R^1\lim_p H^n(F^pC) = 0$ for all $n$.

1. Let $C = \mathbb{Z}$ in degree $0$ with $F^p = \ell^p\mathbb{Z}$ for a prime $\ell$. Find all pages. Show that the first condition holds and the second does not.
2. Let $C' = \mathbb{Z}_\ell$ with $F^p = \ell^p\mathbb{Z}_\ell$. Show that both conditions hold, and that $C \to C'$ is an isomorphism on page $1$, but not on cohomology. Which hypothesis of @thm:spsq-mapping fails?
3. Project. Read Sections 5 to 7 of Boardman's paper. Which condition on the pages must one add to conditional convergence, so that the filtration of $H(C)$ has the limit page as its layers and has no loss at infinity? Check that it holds when all groups $E_1^{p,q}$ are finite.
:::

::: exercise exr:spsq-compute-random {level=2 compute=true}
Write a program that makes a random filtered complex over $\mathbb{F}_2$ with $60$ basis elements in $6$ layers and the degrees $0$, $1$ and $2$. Find the total dimension of each page with @alg:spsq-pages. Check that the last page has the dimension of the cohomology, which you compute from the ranks.
:::

::: exercise exr:spsq-lean-row {level=2 lean=true}
Let the second page of a spectral sequence be $0$ outside the row $q = 0$. Prove that its differential is $0$.

```lean
import Mathlib

open CategoryTheory Limits

example {C : Type*} [Category C] [Abelian C]
    (E : E₂CohomologicalSpectralSequence C)
    (h : ∀ pq : ℤ × ℤ, pq.2 ≠ 0 → IsZero ((E.page 2).X pq))
    (pq pq' : ℤ × ℤ) : (E.page 2).d pq pq' = 0 := by
  sorry
```
:::

::: lean exr:spsq-lean-row
:::
