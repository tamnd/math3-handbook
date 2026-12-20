---
title: Gluing homology
---

Chapter 6 computed the homology of a few spaces from their simplices. For larger spaces this is long, and for spaces with no given simplices it is not possible. This section shows how a space built from simple pieces should get its homology from the pieces, and recalls the algebra that this needs.

## The sphere from two caps

Cover the sphere $S^2$ by the open sets $U = \{ z > -\frac{1}{2} \}$ and $V = \{ z < \frac{1}{2} \}$ (@fig:exc-opening). Each of them is an open disc, so it is contractible and has trivial reduced homology (@cor:shom-contractible). The overlap $U \cap V$ is an open band round the equator. It deformation retracts onto the equator, so $H_1(U \cap V) \cong \mathbb{Z}$ by @thm:shom-homotopy-invariance and @thm:shom-hurewicz.

Let $z$ be a singular $2$-cycle of $S^2$, and suppose that each of its simplices lies in $U$ or in $V$. Then $z = u + v$, where $u$ is a chain in $U$ and $v$ is a chain in $V$. From $\partial z = 0$ we get $\partial u = -\partial v$. This chain lies in $U$ and in $V$, so it is a $1$-cycle of the band. Conversely, a $1$-cycle $c$ of the band bounds in $U$ and in $V$, since these have $H_1 = 0$. If $c = \partial u = \partial v$, then $u - v$ is a $2$-cycle of $S^2$. These two steps are inverse up to boundaries, so we expect
$$ H_2(S^2) \cong H_1(U \cap V) \cong \mathbb{Z} . $$ {#eq:exc-sphere-guess}

Two gaps remain. A $2$-cycle need not be made of small simplices, and Section 7.3 removes this gap by cutting simplices into small pieces. The phrase "inverse up to boundaries" needs an algebra of exact sequences, which Section 7.2 builds. Section 7.4 then proves @eq:exc-sphere-guess and the same result for all spheres.

## Exact sequences of abelian groups

A sequence of homomorphisms of abelian groups
$$ \cdots \to A_{n+1} \xrightarrow{f_{n+1}} A_n \xrightarrow{f_n} A_{n-1} \to \cdots $$
is *exact* at $A_n$ if $\operatorname{im} f_{n+1} = \ker f_n$. It is exact if it is exact at each group that has a map in and a map out. This is the definition of A2 for linear maps (@def:quo-exact-sequence), and the same words apply to groups. Exact sequences hold much information in a short form:

1. $0 \to A \xrightarrow{f} B$ is exact exactly when $f$ is injective.
2. $A \xrightarrow{g} B \to 0$ is exact exactly when $g$ is onto.
3. $0 \to A \xrightarrow{f} B \to 0$ is exact exactly when $f$ is an isomorphism.
4. A [[short-exact-sequence|short exact sequence]] $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ says that $f$ is injective, $g$ is onto and $\operatorname{im} f = \ker g$. So $C \cong B / f(A)$, by the first isomorphism theorem (@thm:hom-first-isomorphism).

In a long exact sequence, a group between two zero groups is zero, and a map between two zero groups is an isomorphism. If $W \to X \xrightarrow{f} Y \to Z$ is exact with $W = Z = 0$, then $f$ is injective by item 1 and onto by item 2. Most computations in this chapter use this rule.

A short exact sequence of abelian groups need not split, unlike the sequences of vector spaces in A2 (@pit:quo-groups-do-not-split). The sequence
$$ 0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0 $$ {#eq:exc-times-two}
is exact, but $\mathbb{Z}$ is not $\mathbb{Z} \oplus \mathbb{Z}/2$, since $\mathbb{Z}$ has no element of order $2$. Abelian groups are the $\mathbb{Z}$-modules, and the splitting lemma of A4 (@thm:modh-split) gives the test. The sequence $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ [[split-exact-sequence|splits]] if $g$ has a right inverse $g'$, and then $B \cong A \oplus C$. If $C$ is free abelian, such a $g'$ exists. Pick for each element of a basis of $C$ one preimage under $g$, and extend linearly.

So a short exact sequence that ends in a free abelian group splits. For example, an exact sequence $0 \to \mathbb{Z} \to B \to \mathbb{Z} \to 0$ forces $B \cong \mathbb{Z}^2$.

::: check chk:exc-examples
1. Let $0 \to \mathbb{Z} \xrightarrow{f} \mathbb{Z} \to B \to 0$ be exact, with $f(1) = m \ge 1$. What is $B$?
2. Let $0 \to A \to \mathbb{Z}^3 \to \mathbb{Z} \to 0$ be exact. Show that $A$ is free of rank $2$.
3. In the argument for @eq:exc-sphere-guess, why is $\partial u$ a cycle?
:::
