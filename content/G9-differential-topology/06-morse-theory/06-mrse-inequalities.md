---
title: Counting
---

Each critical point is a cell, and linear algebra compares the cells of a complex with its homology. The result is a chain of inequalities between the numbers $c_\lambda$ of critical points and the Betti numbers.

## The inequalities

Fix a field $F$. In this section $b_k = \dim_F H_k(M; F)$ is the $k$-th Betti number of $M$ over $F$, with the homology of @sec:coh-coefficients. For $F = \mathbb{Q}$ it is the usual [[betti-number|Betti number]].

::: theorem thm:mrse-inequalities (Morse inequalities) {lean="none: Mathlib has no Morse functions"}
Let $M$ and $f$ be as in @thm:mrse-cw, for example a Morse function on a closed manifold $M$, and let $c_k$ be the number of its critical points of index $k$. Then for each field $F$ and each $k \geq 0$
$$ c_k \geq b_k , $$ {#eq:mrse-weak}
$$ c_k - c_{k-1} + c_{k-2} - \dots \pm c_0 \ \geq \ b_k - b_{k-1} + b_{k-2} - \dots \pm b_0 , $$ {#eq:mrse-strong}
$$ \chi(M) = \sum_\lambda (-1)^\lambda c_\lambda . $$ {#eq:mrse-euler}
Moreover there are integers $r_k \geq 0$ with
$$ \sum_k c_k t^k - \sum_k b_k t^k = (1 + t) \sum_k r_k t^k . $$ {#eq:mrse-polynomial}
:::

These are the **Morse inequalities**, the *weak* ones @eq:mrse-weak and the *strong* ones @eq:mrse-strong.

::: proof
Let $K$ be the finite CW complex of @thm:mrse-cw, and let $C_k$ be its cellular chain group with coefficients in $F$. So $\dim C_k = c_k$, and by @thm:cell-cellular-singular and @thm:coh-uct-homology the complex $C$ has the homology $H_k(K; F) \cong H_k(M; F)$. Let $r_k$ be the rank of $\partial_{k+1} \colon C_{k+1} \to C_k$, with $r_{-1} = 0$. The kernel of $\partial_k$ has the dimension $c_k - r_{k-1}$, so
$$ b_k = c_k - r_{k-1} - r_k . $$
This gives @eq:mrse-weak. Multiply by $t^k$ and add all these equations to get @eq:mrse-polynomial. In the alternating sum of $c_i - b_i = r_i + r_{i-1}$ over $i \leq k$ all terms cancel but $r_k$, so the difference of the two sides of @eq:mrse-strong is $r_k \geq 0$. For $t = -1$ @eq:mrse-polynomial says that $\sum (-1)^k c_k = \sum (-1)^k b_k$. The left side is the Euler characteristic of $K$, computed from its cells, and it is $\chi(M)$ by @thm:cell-euler-invariance.
:::

For a closed manifold @eq:mrse-euler also follows from Chapter 4. Let $\xi$ be a gradient-like field. It has a zero at each critical point, and there it is $(-\mathbf{x}, \mathbf{y})$ with the determinant $(-1)^\lambda$. By @lem:oint-index-diffeo this is the index of the zero, and @thm:oint-poincare-hopf adds these indices to $\chi(M)$.

The strong inequalities say more than the weak ones and the formula for $\chi$ together. Could a Morse function on $S^3$ have the numbers $2, 0, 0, 2$? The weak inequalities hold, and the alternating sum is $\chi(S^3) = 0$. But for $k = 1$ the strong inequality needs $0 - 2 \geq 0 - 1$, and this is false. The reason can be seen: two minima on a connected manifold need a point of index $1$ that connects their two valleys.

::: example ex:mrse-dent (A sphere with a dent)
A Morse function on $S^2$ with one minimum, two maxima and one saddle has the numbers $1, 1, 2$. The difference to the Betti numbers is $(1 + t + 2t^2) - (1 + t^2) = (1 + t)\, t$. So $r_1 = 1$: the boundary of one maximum hits the cell of the saddle, and both together are not needed. Chapter 7 shows how such a pair can be removed.
:::

We can use the inequalities in both directions. A function with few critical points bounds the homology from above. Known homology bounds the number of critical points of all Morse functions from below: there are at least $\sum_k b_k$, for each field. On the torus there are at least four.

## Perfect functions

::: definition def:mrse-perfect (Perfect Morse function) {lean="none: Mathlib has no Morse functions"}
A Morse function as in @thm:mrse-cw is a **perfect Morse function** over the field $F$ if $c_k = \dim_F H_k(M; F)$ for all $k$.
:::

By the proof above this means that all boundary maps over $F$ are $0$. There is one case where this needs no computation.

::: corollary cor:mrse-lacunary (The principle of the gap) {lean="none: Mathlib has no Morse functions"}
Let $M$ and $f$ be as in @thm:mrse-cw, and suppose that no two critical points have indices that differ by exactly $1$. Then $H_k(M; \mathbb{Z})$ is free of rank $c_k$ for each $k$, and $f$ is perfect over each field.
:::

::: proof
In the cellular chain complex of $K$, over $\mathbb{Z}$ or over $F$, each map $\partial_k$ has the source $0$ or the target $0$. So all maps are $0$, and the homology is the complex itself.
:::

For example, all indices can be even, as for the projective spaces of the next section. The torus has perfect functions over each field, with the numbers $1, 2, 1$, but there the corollary says nothing.

Not every closed manifold has a perfect function. A function that is perfect over $\mathbb{Q}$ on a $3$-manifold with the rational homology of $S^3$ would have two critical points, and by @thm:mrse-reeb the manifold would be homeomorphic to $S^3$. The manifold $\mathbb{R}P^3$ has this rational homology, since $H_k(\mathbb{R}P^3)$ for $0 \leq k \leq 3$ is $\mathbb{Z}$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}$. But its fundamental group is not trivial.

## Counting flow lines

The numbers $r_k$ depend on the boundary maps, and @thm:mrse-cw does not say what they are. They can be found from the flow. We state the result without a proof.

Let $M$ be closed, and continue the descending and the ascending discs along the flow as far as possible. We call a gradient-like field a *Morse-Smale field* if each continued descending disc is transverse to each continued ascending disc. A small change of any gradient-like field gives such a field. If the index of $p$ is one more than the index of $q$, there are only finitely many flow lines from $q$ to $p$. Let $n(p, q) \in \mathbb{Z}/2$ be their number modulo $2$. Let $C_k$ be the vector space over $\mathbb{Z}/2$ whose basis is the set of critical points of index $k$. Then
$$ \partial p = \sum_{q} n(p, q) \, q , \qquad p \text{ of index } k, \ q \text{ of index } k - 1 , $$ {#eq:mrse-flow-complex}
defines a chain complex, and its homology is $H_k(M; \mathbb{Z}/2)$ [@nicolaescu2011]. With orientations of the descending discs each flow line gets a sign, and the signed counts give $H_k(M; \mathbb{Z})$.

Section 7.5 proves a form of this result. There the discs are made thick, and the number of flow lines becomes the intersection number of two spheres in a level.

::: check chk:mrse-inequalities
1. A Morse function on a closed $4$-manifold has the numbers $1, 0, 3, 0, 1$. Find $H_k(M; \mathbb{Z})$ for all $k$ and $\chi(M)$.
2. Can a Morse function on the torus have exactly three critical points? Can one have exactly five?
3. A closed connected $n$-manifold with $n \geq 2$ has a Morse function with two minima. What is the smallest number of critical points of index $1$?
4. A Morse function on a closed manifold has no critical point of index $k$. What does this say about $H_k(M; F)$?
:::
