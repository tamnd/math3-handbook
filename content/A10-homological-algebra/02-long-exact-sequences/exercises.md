---
title: Exercises
---

::: exercise exr:lexh-mod-three {level=1}
A complex $C$ of free abelian groups has $H^0(C) = \mathbb{Z} \oplus \mathbb{Z}/9$ and no other cohomology. Find $H^i(C/3C)$ for all $i$.
:::

::: exercise exr:lexh-zero-map {level=1}
Show that the cone of the zero morphism $0\colon A \to B$ is $A[1] \oplus B$. What does @eq:lexh-cone-long become?
:::

::: exercise exr:lexh-cone-iso {level=1}
Let $f\colon A \to B$ be an isomorphism of complexes. Write a homotopy that shows that $\operatorname{cone}(f)$ is contractible, and check it. (Hint: change $h$ in @eq:lexh-cone-identity.)
:::

::: exercise exr:lexh-acyclic-term {level=1}
Let $0 \to A \to B \to C \to 0$ be a short exact sequence of complexes in an abelian category, and let $A$ be acyclic. Which terms of the long exact sequence vanish, and what follows for $B \to C$? What do you get if $H^i(A) = 0$ only for $i \neq 0$?
:::

::: exercise exr:lexh-natural {level=2}
Prove @prop:lexh-natural with @prop:lexh-delta-formula.
:::

::: exercise exr:lexh-homotopic-cones {level=2}
Let $f\colon A \to B$, $f'\colon A' \to B'$, $\alpha\colon A \to A'$ and $\beta\colon B \to B'$ be morphisms of complexes, and let $\beta f - f'\alpha = dt + td$ for a homotopy $t$.

1. Show that $u(a, b) = (\alpha a,\ \beta b + ta)$ is a morphism $\operatorname{cone}(f) \to \operatorname{cone}(f')$ with $u\iota = \iota'\beta$ and $\pi' u = \alpha[1]\pi$.
2. Deduce that homotopic morphisms $f, f'\colon A \to B$ have isomorphic cones.
:::

::: exercise exr:lexh-composite {level=2}
Let $f\colon A \to B$ be a morphism of complexes, and let $e\colon A' \to A$ and $g\colon B \to B'$ be homotopy equivalences. Show that $\operatorname{cone}(fe)$, $\operatorname{cone}(f)$ and $\operatorname{cone}(gf)$ are homotopy equivalent. (Hint: use @exr:lexh-homotopic-cones, @eq:lexh-hom-out and the five lemma.)
:::

::: exercise exr:lexh-euler {level=2}
Let $0 \to A \to B \to C \to 0$ be a short exact sequence of complexes of vector spaces, and let $\chi(A) = \sum_i (-1)^i \dim H^i(A)$ when the cohomology of $A$ has finite total dimension.

1. Show that if two of the three complexes have cohomology of finite total dimension, so has the third, and then $\chi(B) = \chi(A) + \chi(C)$. The terms of the complexes may have infinite dimension.
2. Show that $\chi(\operatorname{cone}(f)) = \chi(B) - \chi(A)$ for every morphism $f\colon A \to B$ of such complexes.
:::

::: exercise exr:lexh-filtered {level=2}
Prove @prop:lexh-filtered. (Hint: part 1 is a chase with elements. For part 2 use @prop:chcx-exact-functors.)
:::

::: exercise exr:lexh-two-of-three {level=2}
Let $(\alpha, \beta, \gamma)$ be a morphism of short exact sequences of complexes in an abelian category. Show that if two of $\alpha$, $\beta$ and $\gamma$ are quasi-isomorphisms, so is the third. Give an example in which $\alpha$ and $\gamma$ are $0$ and $\beta$ is not $0$ on cohomology.
:::

::: exercise exr:lexh-not-split {level=3}
Let $A \to B \to C$ be a degreewise split sequence in an additive category, with $s$, $r$ and $\theta$ as in @thm:lexh-split-cone.

1. Show that every other choice of the splittings is $s' = s + fu$ and $r' = r - ug$ with a family $u^i\colon C^i \to A^i$, and that $\theta' = \theta + du - ud$.
2. Deduce that one can choose $s$ to commute with $d$ exactly when $\theta\colon C \to A[1]$ is homotopic to $0$.
3. Show that $0 \to \mathbb{Z} \to \operatorname{cone}(1_{\mathbb{Z}}) \to \mathbb{Z}[1] \to 0$ splits in each degree and does not split as a sequence of complexes.
:::

::: exercise exr:lexh-hexagon {level=3}
A *periodic complex* consists of two abelian groups $C^0, C^1$ and homomorphisms $d\colon C^0 \to C^1$ and $d\colon C^1 \to C^0$ with both $d^2 = 0$. So the degrees are integers modulo $2$. It has two cohomology groups $H^0$ and $H^1$.

1. Show that a short exact sequence of periodic complexes gives an exact hexagon of six groups.
2. Suppose that $H^0(C)$ and $H^1(C)$ are finite, and put $h(C) = |H^0(C)| / |H^1(C)|$. Show that $h(B) = h(A) h(C)$ in a short exact sequence in which all these groups are finite.
3. Let $C^0$ and $C^1$ be finite. Show that $h(C) = |C^0| / |C^1|$. So $h(C) = 1$ when they have the same order.
:::

::: exercise exr:lexh-triple {level=3}
Prove @prop:lexh-triple. List the commutative pieces of the braid, and name for each the morphism of short exact sequences that proves it.
:::

::: exercise exr:lexh-negative {level=3}
Let $\mathcal{A}$ be abelian. Call a sequence $A \to B \to Z \to A[1]$ in $\mathsf{K}(\mathcal{A})$ *distinguished* when it is isomorphic to a cone triangle $(f, \iota, \pi)$, and *negative* when it is isomorphic to one of the sequences $(f, \iota, -\pi)$. An isomorphism consists of isomorphisms $\alpha$, $\beta$, $\gamma$ and $\alpha[1]$.

1. Show that if $(u, v, w)$ is negative, so is $(v, w, -u[1])$. So @thm:lexh-rotation has the same form for negative sequences.
2. Show that for a short exact sequence of complexes the negative sequence of $f$ gives the connecting morphism $\delta$ without a sign.
3. Let $f = 3\colon \mathbb{Z} \to \mathbb{Z}$. Show that $\operatorname{Hom}_{\mathsf{K}(\mathsf{Ab})}(\operatorname{cone}(f), \operatorname{cone}(f)) = \mathbb{Z}/3$, and that $(f, \iota, \pi)$ is not negative.
:::

::: exercise exr:lexh-couple {level=4 source=weibel1994}
Project. Let $C$ be a bounded complex of free abelian groups of finite rank and $p$ a prime. Let $D$ be the sum of the $H^i(C)$ and $E$ the sum of the $H^i(C/pC)$. The long exact sequence of @eq:lexh-n for $n = p$ is an exact triangle $D \xrightarrow{p} D \xrightarrow{\rho} E \xrightarrow{\delta} D$.

1. Put $D' = pD$ and $E' = \ker \beta / \operatorname{im} \beta$. Find morphisms that make $D' \to D' \to E' \to D'$ exact, with $p$ as the first one. (Hint: send $px$ to the class of $\rho(x)$.)
2. Repeat this. Show that a summand $\mathbb{Z}/p^k$ of $H^{i+1}(C)$ gives two classes that survive to the step $k$, and that the connecting composite of that step joins them.
3. Which part of $H(C)$ do the groups $E$ of all steps determine? Compare with the Bockstein spectral sequence in [@weibel1994, Section 5.9].
:::

::: exercise exr:lexh-realize {level=4 source=weibel1994}
Project. Which long exact sequences of $R$-modules come from a short exact sequence of complexes of $R$-modules?

1. Let $R$ be a field. Show that every long exact sequence comes from one.
2. Let $R = \mathbb{Z}/4$, and consider the exact sequence $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$. Read it as $H^0(B) \to H^0(C) \to H^1(A) \to H^1(B) \to H^1(C)$, with $H^0(B) = \mathbb{Z}/2$, and all other groups $0$. Show that it does not come from complexes over $\mathbb{Z}/4$.
3. Show that the same sequence comes from complexes of abelian groups. Which property of the ring decides? (Hint: read Chapter 5 on $\operatorname{Ext}^3$.)
:::

::: exercise exr:lexh-compute-bockstein {level=2 compute=true}
Write a program that takes a bounded complex $C$ of free abelian groups of finite rank and a prime $p$, and returns the matrices of all $\beta\colon H^i(C/pC) \to H^{i+1}(C/pC)$. Test $\beta^2 = 0$ on random complexes. Compare the rank of $\beta$ with the number of summands $\mathbb{Z}/p$ in the cohomology of $C$, which you find with @alg:chcx-cohomology.
:::

::: exercise exr:lexh-lean-cone {level=2 lean=true}
Mathlib has the cone as `CochainComplex.mappingCone`, and its cone triangle is distinguished in the homotopy category. Prove that a morphism with an acyclic cone is a quasi-isomorphism.

```lean
import Mathlib

open CategoryTheory

example {V : Type*} [Category V] [Abelian V] {A B : CochainComplex V ℤ}
    (f : A ⟶ B) (h : (CochainComplex.mappingCone f).Acyclic) : QuasiIso f := by
  sorry
```
:::

::: lean exr:lexh-lean-cone
:::
