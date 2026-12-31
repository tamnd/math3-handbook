---
title: What is known
---

The formula holds for every generalized Cartan matrix, not only for the symmetrizable ones. The known proofs use geometry, so we state the result without proof.

## Matrices that are not symmetrizable

Our proof used the Casimir operator in @prop:wkch-linkage, and the Casimir operator needs the invariant form of Chapter 3. That form needs a symmetrizable matrix. For the matrix of @ex:gcmx-not-symmetrizable the proof does not apply.

::: theorem thm:wkch-kumar-mathieu (Kumar, Mathieu) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $A$ be a generalized Cartan matrix, not necessarily symmetrizable, and let $\Lambda \in P_+$. Then $\operatorname{ch} L(\Lambda)$ satisfies @eq:wkch-character-formula. In particular, @eq:wkch-denominator holds for $\mathfrak{g}(A)$.
:::

The second statement follows from the first as in @sec:wkch-denominator, with the trivial module. Kumar proved the theorem in 1987 [@kumar1987]. The review of his paper in zbMATH describes the method. He works with the group $G$ of $\mathfrak{g}(A)$, a Borel subgroup $B$, and the Schubert varieties $X_w$ in $G/B$ for $w \in W$. He proves that they are normal, and he proves Demazure's character formula for them. The character formula and the denominator identity follow.

Mathieu gave a second proof in 1988 [@mathieu1988]. By its review, he proves vanishing theorems for the cohomology of line bundles on the Schubert varieties. From these he gets Demazure's formula for every Kac-Moody algebra, and then the character formula, by an argument of Heckman.

## Where the formula goes

For an affine matrix the denominator identity is a product formula in two variables, or in one after a specialization. Chapter 8 reads it in this way. For $\widehat{\mathfrak{sl}}_2$ it is Jacobi's triple product, and for the other affine matrices it gives the Macdonald identities.

Chapter 8 also divides the principal specializations of level $3$ of $\widehat{\mathfrak{sl}}_2$ by @eq:wkch-odd-parts. The quotients are the products of the Rogers-Ramanujan identities. @exr:wkch-principal-level-three computes the first terms of one of them. Chapter 10 writes the characters of affine algebras with theta functions, and finds how they change under $\tau \mapsto -1/\tau$.
