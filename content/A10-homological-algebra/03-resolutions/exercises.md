---
title: Exercises
---

::: exercise exr:resl-z6-z36 {level=1}
Find a free resolution of $\mathbb{Z}/6$ over $\mathbb{Z}/36$, and show that $\operatorname{pd} \mathbb{Z}/6 = \infty$ over this ring.
:::

::: exercise exr:resl-zn-over-z {level=1}
Show that the sequence $0 \to \mathbb{Z}/n \to \mathbb{Q}/\mathbb{Z} \xrightarrow{n} \mathbb{Q}/\mathbb{Z} \to 0$ of @ex:resl-z-injective is exact for $n \geq 1$. For $m \geq 1$ apply $\operatorname{Hom}(\mathbb{Z}/m, -)$ to the two injective terms, and find the cohomology.
:::

::: exercise exr:resl-lift-three {level=1}
Let $P$ be the resolution $\mathbb{Z} \xrightarrow{4} \mathbb{Z}$ of $\mathbb{Z}/4$. Find all lifts of multiplication by $3$ on $\mathbb{Z}/4$ to $P$, and a homotopy between any two of them.
:::

::: exercise exr:resl-pd-sum {level=1}
Show that $\operatorname{pd}(M \oplus N) = \max(\operatorname{pd} M, \operatorname{pd} N)$ in an abelian category with enough projectives.
:::

::: exercise exr:resl-unique {level=2}
Prove @cor:resl-unique from @thm:resl-comparison.
:::

::: exercise exr:resl-schanuel {level=2}
Prove @prop:resl-schanuel. (Hint: let $W$ be the kernel of $(f, -f')\colon P \oplus P' \to M$. Show with covers that $W \to P'$ is epi with kernel $K$.)
:::

::: exercise exr:resl-finite-groups {level=2}
Show that $0$ is the only projective object in the category of finite abelian groups. (Hint: lift a nonzero map $P \to \mathbb{Z}/p$ through $\mathbb{Z}/p^m$ for every $m$.)
:::

::: exercise exr:resl-product {level=2}
Let $I$ be the product of a family of objects $I_j$ in an abelian category, and assume that it exists. Show that $I$ is injective when all $I_j$ are, and that all $I_j$ are injective when $I$ is.
:::

::: exercise exr:resl-zn-injective {level=2}
Show with Baer's criterion that $\mathbb{Z}/n$ is an injective module over $\mathbb{Z}/n$. Is $\mathbb{Z}/2$ injective over $\mathbb{Z}/4$, and over $\mathbb{Z}/6$?
:::

::: exercise exr:resl-finite-index {level=2}
Let $A$ be a torsion-free abelian group and $B$ a subgroup of finite index. Show that an injective hull of $A$ is an injective hull of $B$. Give an example of a group $A$ with torsion for which this is false.
:::

::: exercise exr:resl-minimal-summand {level=3}
Prove @prop:resl-minimal-injective.

1. Let $\varphi\colon I \to J$ and $\psi\colon J \to I$ lift $1_M$. Show by induction on $n$ that $\psi^n\varphi^n$ is an isomorphism.
2. Deduce that $J \cong I \oplus T$ for a complex $T$ of injective modules, and that $T$ is contractible.
3. Show that $T = 0$ when $J$ is minimal too, and that $I$ has the length $\operatorname{id} M$.
:::

::: exercise exr:resl-pid {level=3}
Let $R$ be a principal ideal domain. Show that $\operatorname{id} M \leq 1$ for every $R$-module $M$. For which finitely generated $M$ is $\operatorname{id} M = 0$?
:::

::: exercise exr:resl-truncated-hull {level=3}
Let $k$ be a field, $n \geq 1$ and $R = k[x]/(x^n)$. Show that $R$ is an injective $R$-module, and that $x^{n-1}R \subseteq R$ makes it an injective hull of $k$. Find the minimal injective resolution of $k$.
:::

::: exercise exr:resl-finite-space {level=3}
Let $X$ be a finite topological space, and let $U_x$ be the smallest open set that contains $x$. Show that $\mathsf{Sh}(X, \mathsf{Ab})$ has enough projectives. (Hint: show that $\operatorname{Hom}(\mathbb{Z}_{U_x}, \mathcal{F}) \cong \mathcal{F}(U_x) = \mathcal{F}_x$ for the sheaf $\mathbb{Z}_{U_x}$ of @sec:resl-enough-injectives.)
:::

::: exercise exr:resl-finitistic {level=4 source=cummings2024}
Let $R$ be a finite dimensional algebra over a field $k$. The *finitistic dimension* of $R$ is the supremum of the numbers $\operatorname{pd} M$ over all finitely generated modules $M$ with $\operatorname{pd} M < \infty$.

1. Show that it is $0$ for $R = k[x]/(x^n)$.
2. Let $R$ be the ring of upper triangular $2 \times 2$ matrices over $k$. Show that it is $1$. (Hint: $\operatorname{rad} P$ is projective for each of the two indecomposable projective modules $P$.)
3. Project. Is the finitistic dimension finite for every $R$? Read about this question, the finitistic dimension conjecture, and report for which classes of algebras the answer is known.
:::

::: exercise exr:resl-perfect {level=4 source=bass1960}
A ring $R$ is *left perfect* when every left $R$-module has a projective cover (@sec:resl-hulls).

1. Show that $\mathbb{Z}/2$ has no projective cover over $\mathbb{Z}$. So $\mathbb{Z}$ is not perfect.
2. Let $R = k[x]/(x^2)$ for a field $k$. Show that $R$ is perfect.
3. Project. The title of Bass's paper [@bass1960] announces a homological generalization of semiprimary rings. Read the paper or a textbook on perfect rings, and prove one direction of one characterization that you find.
:::

::: exercise exr:resl-ranks {level=2 compute=true}
Let $R = \mathbb{F}_2[x, y]/(x^2, y^2)$. Compute the ranks of the first ten terms of the minimal free resolution of $\mathbb{F}_2$ over $R$. Then prove the formula that you see. (Hint: tensor two resolutions over $\mathbb{F}_2$.)
:::

::: exercise exr:resl-lean {level=2 lean=true}
Show in Lean that two projective resolutions of an object of an abelian category are homotopy equivalent.

```lean
import Mathlib

open CategoryTheory

example {C : Type*} [Category C] [Abelian C] {X : C}
    (P Q : ProjectiveResolution X) :
    Nonempty (HomotopyEquiv P.complex Q.complex) := by
  sorry
```
:::

::: lean exr:resl-lean
:::
