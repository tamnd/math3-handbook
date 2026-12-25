---
title: Exercises
---

::: exercise exr:dbcx-subcomplex {level=1}
Let $B$ be a subcomplex of $C$, with $F^0C = C$, $F^1C = B$ and $F^2C = 0$. Write down $E_1$, $d_1$ and $E_2$. Which long exact sequence do you get?
:::

::: exercise exr:dbcx-square {level=1}
Let $C$ have the term $k$ at $(0, 0)$, $(1, 0)$, $(0, 1)$ and $(1, 1)$. The map $d_I$ on the row $0$ is an isomorphism, and all other maps are $0$. Find both second pages.
:::

::: exercise exr:dbcx-one-row {level=1}
Let $C$ be a double complex with $C^{p,q} = 0$ for $q \neq 0$. From which page on is each of its two sequences equal to its limit?
:::

::: exercise exr:dbcx-brutal {level=1}
Let $F^pC^n = C^n$ for $n \geq p$ and $F^pC^n = 0$ for $n < p$. Find $E_1$ and $E_2$.
:::

::: exercise exr:dbcx-snake {level=2}
Prove the snake lemma (@thm:chcx-snake) by the two sequences of a double complex with two rows. Which differential is the inverse of the connecting morphism?
:::

::: exercise exr:dbcx-truncation {level=2}
Let $F^pC = \tau^{\leq -p}C$, with the truncations of @def:chcx-truncation. Show that this is a filtration, find $E_1$, and show that all $d_r$ with $r \geq 1$ are $0$.
:::

::: exercise exr:dbcx-first-differential {level=2}
Prove @prop:dbcx-first-differential.
:::

::: exercise exr:dbcx-resolution-each {level=2}
(a) Prove @prop:dbcx-resolution-each. (b) Let $C^{p,q} = \mathbb{Z}/4$ for all $p$ and all $q \leq 0$, with $d_I = d_{II} = 2$. Show that part 2 is false for this $C$.
:::

::: exercise exr:dbcx-tor-z4 {level=2}
Compute $\operatorname{Tor}_n^{\mathbb{Z}/4}(\mathbb{Z}/2, \mathbb{Z}/2)$ for all $n$ from @eq:dbcx-quotient-tor, the groups over $\mathbb{Z}$, and $\operatorname{Tor}_1^{\mathbb{Z}/4}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$.
:::

::: exercise exr:dbcx-page-one {level=2}
Let $f\colon C \to C'$ be a morphism of complexes with bounded filtrations that is an isomorphism on $E_1$. Show that $F^pC \to F^pC'$ is a quasi-isomorphism for all $p$. Show by an example with two layers that an isomorphism on $E_2$ is not enough.
:::

::: exercise exr:dbcx-couple-agrees {level=3}
Prove @prop:dbcx-couple-agrees with the formula for the derived couples in @prop:spsq-explicit.
:::

::: exercise exr:dbcx-ext-second {level=3}
Let $R \to S$ be a homomorphism of rings, $A$ a left $R$-module and $B$ a left $S$-module. Prove that
$$ E_2^{p,q} = \operatorname{Ext}_S^p\big(\operatorname{Tor}_q^R(S, A), B\big) \Rightarrow \operatorname{Ext}_R^{p+q}(A, B) . $$
What does it say if $S$ is flat as a right $R$-module? Compare with @thm:dbcx-change-rings.
:::

::: exercise exr:dbcx-power-series {level=3}
Let $C$ be $k[x] \xrightarrow{1 - x} k[x]$ in the degrees $0$ and $1$, with $F^pC = x^pC$ for $p \geq 0$ and $F^pC = C$ for $p < 0$. Compare $E_1$ with $H(C)$. What happens for $k[[x]]$?
:::

::: exercise exr:dbcx-tensor {level=3}
Let $C$ and $C'$ be complexes over a field with bounded filtrations. Give $C \otimes C'$ the filtration by $\sum_{i+j=p} F^iC \otimes F^jC'$, and assume that it is bounded. Show that its page $E_r$ is the tensor product of the pages of $C$ and $C'$, for all $r \geq 0$.
:::

::: exercise exr:dbcx-triple {level=4}
*Project.* A triple complex has three commuting differentials. Define its total complex and three filtrations. Express each $E_2$ by the sequences of double complexes. In which order can one take the three cohomologies, and how many different pages do you find in small examples over $\mathbb{F}_2$?
:::

::: exercise exr:dbcx-formal {level=4 source=delignegriffithsmorgansullivan1975}
Let $A$ be a dg algebra over a field. Let $a$, $b$, $c$ be cocycles with $ab = dx$ and $bc = dy$. The *Massey product* of their classes is the class of $xc - (-1)^{|a|}ay$, up to $[a]H(A) + H(A)[c]$. Show that it is well defined, and that it contains $0$ if $A$ is joined to $H(A)$ by quasi-isomorphisms of dg algebras. Then $A$ is called *formal*. Show that the complex $C(\mathfrak{h}, k)$ of the Heisenberg Lie algebra is not formal. The cited paper proves that the real differential forms of a compact Kähler manifold are formal.
:::

::: exercise exr:dbcx-random {level=2 compute=true}
Make $100$ random double complexes with commuting squares over $\mathbb{F}_3$. Compute both sequences with @alg:dbcx-two and compare the limits. How often does a $d_2$ occur that is not $0$?
:::

::: exercise exr:dbcx-lean {level=2 lean=true}
Prove in Lean the case of two exact rows: let $f\colon A \to B$ be a homomorphism with $fd = df$, where $A$ and $B$ are abelian groups with an endomorphism $d$ and $\ker d = \operatorname{im} d$. Then $D(a, b) = (-da, fa + db)$ has the same property on $A \times B$.
:::

::: lean exr:dbcx-lean
:::
