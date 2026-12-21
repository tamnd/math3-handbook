---
title: Ultrafilters and compactness
---

In F3 an ultrafilter on a set $X$ is a filter $\mathcal{U}$ that contains $A$ or $X \setminus A$ for each $A \subseteq X$ (@def:club-ultrafilter). It is the same as a maximal filter, and it contains a part of each union that it contains, $A \cup B \in \mathcal{U}$ giving $A \in \mathcal{U}$ or $B \in \mathcal{U}$ (@prop:club-ultrafilter-char). By induction, if $X = A_1 \cup \dots \cup A_k$, then $\mathcal{U}$ contains some $A_i$. With the axiom of choice, each filter lies in an ultrafilter, by Zorn's lemma (@thm:club-ultrafilter-exists). The principal ultrafilter at a point $a$ is the family of the sets that hold $a$. It converges to $a$, since each neighbourhood of $a$ holds $a$. @fig:fil-ultrafilter shows the choices that an ultrafilter makes.

::: figure fig:fil-ultrafilter {fig=g1-fil-ultrafilter width=1.0}
An ultrafilter $\mathcal{U}$ on the square takes one side of each split of the square in two. (a) It takes the left half. (b) It takes the outside of a disc. (c) It takes the lower part. (d) The three sets it took meet in a set of $\mathcal{U}$, which is not empty.
:::

## Ultrafilters converge to their cluster points

::: lemma lem:fil-ultra-cluster (Cluster points of an ultrafilter)
An ultrafilter converges to each of its cluster points.
:::

::: proof
Let $x$ be a cluster point of $\mathcal{U}$, and let $N$ be a neighbourhood of $x$. If $N \notin \mathcal{U}$, then $X \setminus N \in \mathcal{U}$, and $N$ does not meet this member. This is false, so $N \in \mathcal{U}$, and $\mathcal{U} \to x$.
:::

::: lean lem:fil-ultra-cluster
:::

::: proposition prop:fil-image-ultrafilter (Images of ultrafilters)
Let $f \colon X \to Y$ be a map and $\mathcal{U}$ an ultrafilter on $X$. Then $f(\mathcal{U})$ is an ultrafilter on $Y$.
:::

::: lean prop:fil-image-ultrafilter
:::

The proof is @exr:fil-image-ultra. Chapter 9 uses this fact with the projections of a product onto its factors.

The nets that match the ultrafilters have a name.

::: definition def:fil-universal-net (Universal net)
A net in $X$ is a **universal net** when for each $A \subseteq X$ it is eventually in $A$ or eventually in $X \setminus A$.
:::

::: lean def:fil-universal-net
:::

A net is universal exactly when its filter of tails is an ultrafilter, since the filter of tails holds the sets that the net is eventually in. A net that is constant from some index on is universal. A universal sequence is constant from some index on (@exr:fil-universal-sequence), so universal nets need larger index sets. By @lem:fil-ultra-cluster and part 1 of @thm:fil-nets-filters, a universal net converges to each of its cluster points. J. L. Kelley showed in 1950 that each net has a universal subnet [@kelley1950conv]; @exr:fil-universal-subnet gives the proof, which takes an ultrafilter that contains the filter of tails.

## Compactness

Compactness asks that each open cover have a finite subcover. With filters it becomes a statement about limits.

::: theorem thm:fil-compact-ultrafilters (Compactness by filters)
For a space $X$ these statements are equivalent.

1. $X$ is compact.
2. Each filter on $X$ has a cluster point.
3. Each ultrafilter on $X$ converges.
:::

::: proof
(1) implies (2). Let $\mathcal{F}$ be a filter on $X$. The closed sets $\overline{A}$ with $A \in \mathcal{F}$ have the finite intersection property, since $\overline{A_1} \cap \dots \cap \overline{A_k}$ contains $A_1 \cap \dots \cap A_k$, which is a member of $\mathcal{F}$ and so is not empty. By @thm:tcpt-fip some point $x$ lies in each $\overline{A}$, and it is a cluster point of $\mathcal{F}$.

(2) implies (3). An ultrafilter has a cluster point, and it converges to this point by @lem:fil-ultra-cluster.

(3) implies (1). This is @exr:fil-compact-proof. It starts from a family of closed sets with the finite intersection property and extends the filter that it generates to an ultrafilter.
:::

::: lean thm:fil-compact-ultrafilters
:::

The step from (3) to (1) uses the existence of ultrafilters, and so the axiom of choice. The step from (1) to (3) needs no choice.

*The square is compact.* Statement 3 gives a proof that $[0, 1]^2$ is compact. Let $\mathcal{U}$ be an ultrafilter on the square. Cut the square into four squares of side $\tfrac12$, each with its left and lower edges and without its right and upper edges, except on the outer edges of $[0, 1]^2$. The four parts are disjoint and cover the square, so exactly one of them is in $\mathcal{U}$. Cut this one into four in the same way, and go on. The closures of the chosen squares are nested and closed, with sides $2^{-k}$, so they meet in one point $x$. A ball $B(x, r)$ contains each chosen square with $\sqrt{2} \cdot 2^{-k} < r$, so it is in $\mathcal{U}$, and $\mathcal{U} \to x$. @fig:fil-compact shows four steps.

::: figure fig:fil-compact {fig=g1-fil-compact width=0.6}
An ultrafilter $\mathcal{U}$ on $[0, 1]^2$ chooses one of four squares at each step. The chosen squares of sides $\tfrac12$, $\tfrac14$, $\tfrac18$ and $\tfrac1{16}$ are drawn in darker tints. They close in on the point $x$, and $\mathcal{U}$ converges to $x$.
:::

The proof uses two facts: we can cut the square into finitely many small pieces, and nested closed squares meet. They are the two halves of the theorem of N3 that a complete and totally bounded metric space is compact. Chapter 9 proves with ultrafilters that each product of compact spaces is compact, and @exr:fil-product-convergence gives the first step.

::: theorem thm:fil-compact-nets (Compactness by nets)
A space $X$ is compact exactly when each net in $X$ has a convergent subnet.
:::

::: proof
Let $X$ be compact and let $(x_d)$ be a net in $X$. By @thm:fil-compact-ultrafilters its filter of tails has a cluster point $x$. By part 1 of @thm:fil-nets-filters, $x$ is a cluster point of the net, and @thm:fil-cluster-subnet gives a subnet that converges to $x$.

Conversely, let each net have a convergent subnet, and let $\mathcal{F}$ be a filter on $X$. The net of $\mathcal{F}$ has a convergent subnet, so it has a cluster point $x$ by @thm:fil-cluster-subnet. By parts 1 and 2 of @thm:fil-nets-filters, $x$ is a cluster point of $\mathcal{F}$. So each filter has a cluster point, and $X$ is compact by @thm:fil-compact-ultrafilters.
:::

::: lean thm:fil-compact-nets
:::

Compare this with @prop:tcpt-omega-one: the space $[0, \omega_1)$ is sequentially compact and not compact. Each sequence in it has a convergent subsequence, but the net $(\alpha)_{\alpha < \omega_1}$ has no cluster point in $[0, \omega_1)$. For each $\beta < \omega_1$ the neighbourhood $[0, \beta + 1)$ of $\beta$ holds no $x_\alpha$ with $\alpha > \beta$. So the net has no convergent subnet.

## Ultrafilters of a Boolean algebra {#sec:fil-link-f2 link=F2}

The subsets of $X$ form a [[boolean-algebra|Boolean algebra]] $\mathcal{P}(X)$, with union, intersection and complement. A filter on $X$ is a [[boolean-filter|filter]] of this algebra, and an ultrafilter on $X$ is an [[ultrafilter|ultrafilter]] of it. F2 proved Stone's theorem: each Boolean algebra $B$ is isomorphic to an algebra of subsets of the set of its ultrafilters. The [[stone-representation|Stone representation]] sends $b$ to the set of the ultrafilters that contain $b$. These sets form a basis of a topology on the set of ultrafilters. With it, the set of ultrafilters is a compact Hausdorff space, the Stone space of $B$. In it the sets $\{ \mathcal{U} : b \in \mathcal{U} \}$ are both open and closed. For $B = \mathcal{P}(\mathbb{N})$ the Stone space is the space $\beta \mathbb{N}$ of the ultrafilters on $\mathbb{N}$, which Chapter 9 builds as a compactification of $\mathbb{N}$.

::: check chk:fil-ultrafilters
1. Let $\mathcal{U}$ be a nonprincipal ultrafilter on $\mathbb{N}$, and view $\mathbb{N}$ as a subspace of $\mathbb{R}$. Does $\mathcal{U}$ converge in $\mathbb{R}$? Which statement of @thm:fil-compact-ultrafilters fails for $\mathbb{R}$?
2. On a space with the discrete topology, which ultrafilters converge?
3. In the proof that $[0, 1]^2$ is compact, why does $B(x, r)$ contain the chosen square of side $2^{-k}$ when $\sqrt{2} \cdot 2^{-k} < r$?
:::
