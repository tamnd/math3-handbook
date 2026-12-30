---
title: The intersection poset
---

@sec:har-opening ordered the plane, the lines and their points of intersection by reverse inclusion. This section does the same for every arrangement. The order has a least element, and its lower intervals are lattices of flats of vector matroids. Its Möbius function defines the characteristic polynomial.

::: definition def:har-intersection-poset (Intersection poset) {lean="none: Mathlib has `AffineSubspace` and `OrderDual` but no intersection poset of an arrangement; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$. Its **intersection poset** $L(\mathcal{A})$ is the set of the nonempty sets $\bigcap \mathcal{B}$ with $\mathcal{B} \subseteq \mathcal{A}$, ordered by reverse inclusion: $x \le y$ when $y \subseteq x$. For $x \in L(\mathcal{A})$ let $\mathcal{A}_x = \{ H \in \mathcal{A} : x \subseteq H \}$.
:::

The whole space $\mathbb{K}^n = \bigcap \emptyset$ lies in $L(\mathcal{A})$, and it is the least element $\hat{0}$. Each $H \in \mathcal{A}$ lies in $L(\mathcal{A})$. Many sets $\mathcal{B}$ can give the same element $x$, and the largest of them is $\mathcal{A}_x$. Indeed, if $x = \bigcap \mathcal{B}$, then $\mathcal{B} \subseteq \mathcal{A}_x$, so $\bigcap \mathcal{A}_x \subseteq x \subseteq \bigcap \mathcal{A}_x$. For the empty arrangement, $L(\emptyset) = \{ \mathbb{K}^n \}$. In case 1 of @sec:har-opening the three points are maximal elements, so $L(\mathcal{A})$ has no greatest element there.

::: proposition prop:har-geometric (The intervals are geometric) {lean="none: Mathlib has `Set.Iic` and `IsAtomistic` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$.

1. Let $\mathcal{A}$ be central, and let $M$ be the vector matroid on the set $\mathcal{A}$ given by $H \mapsto a_H$ (@prop:mtd-vectors). Then $M$ is simple, and $x \mapsto \mathcal{A}_x$ is an isomorphism from $L(\mathcal{A})$ onto $L(M)$, with the inverse $F \mapsto \bigcap F$. The flat $\mathcal{A}_x$ has the rank $n - \dim x$. So $L(\mathcal{A})$ is a geometric lattice with the rank function $\rho(x) = n - \dim x$.
2. For each $x \in L(\mathcal{A})$, the arrangement $\mathcal{A}_x$ is central, and the interval $[\hat{0}, x]$ is $L(\mathcal{A}_x)$. Each interval of $L(\mathcal{A})$ is a geometric lattice, and each maximal chain of $[\hat{0}, x]$ has the length $n - \dim x$.
3. The poset $L(\mathcal{A})$ is a lattice exactly when $\mathcal{A}$ is central.
:::

::: proof
1. Let $p \in \bigcap \mathcal{A}$, and for $\mathcal{B} \subseteq \mathcal{A}$ let $Z(\mathcal{B})$ be the null space of $A_{\mathcal{B}}$. By @thm:solution-structure, $\bigcap \mathcal{B} = p + Z(\mathcal{B})$. No $a_H$ is $0$, so $M$ has no loop. Let $H \neq K$ in $\mathcal{A}$. If $a_K = c \, a_H$, then $b_K = a_K \cdot p = c \, b_H$ and $H = K$, which is false. So $M$ has no parallel elements, and $M$ is simple. The rank of a set $\mathcal{B}$ in $M$ is $\operatorname{rank} \mathcal{B}$ (@sec:mtd-rank).

   We show: $\bigcap \mathcal{B} \subseteq H$ exactly when $\operatorname{rank}(\mathcal{B} \cup \{H\}) = \operatorname{rank} \mathcal{B}$. If the ranks are equal, the span of the $a_K$ with $K \in \mathcal{B}$ contains $a_H$ by @prop:subspace-dimension. Then $a_H \cdot v = 0$ for $v \in Z(\mathcal{B})$, and $\bigcap \mathcal{B} = p + Z(\mathcal{B}) \subseteq H$. If $\bigcap \mathcal{B} \subseteq H$, then $\bigcap (\mathcal{B} \cup \{H\}) = \bigcap \mathcal{B}$, and the ranks are equal by @eq:har-dim.

   So $\mathcal{A}_{\bigcap \mathcal{B}} = \operatorname{cl}(\mathcal{B})$ by @def:mtd-closure, and $\mathcal{A}_x$ is a flat for each $x \in L(\mathcal{A})$ (@thm:mtd-closure). For a flat $F$ we get $\mathcal{A}_{\bigcap F} = \operatorname{cl}(F) = F$, and $\bigcap \mathcal{A}_x = x$ was shown above. So the two maps are inverse bijections. If $x \le y$, then $y \subseteq x$ and $\mathcal{A}_x \subseteq \mathcal{A}_y$. If $F \subseteq G$, then $\bigcap G \subseteq \bigcap F$, that is $\bigcap F \le \bigcap G$. Finally, $x = \bigcap \mathcal{B}$ gives $r(\mathcal{A}_x) = r(\mathcal{B}) = n - \dim x$ by @eq:har-dim. By @thm:glt-correspondence, part 1, $L(M)$ is a geometric lattice with the rank function $r$.
2. Since $x \subseteq \bigcap \mathcal{A}_x$, the arrangement $\mathcal{A}_x$ is central. Let $y \in L(\mathcal{A})$ with $y \le x$, so $x \subseteq y$. Write $y = \bigcap \mathcal{B}$. Each $H \in \mathcal{B}$ contains $x$, so $\mathcal{B} \subseteq \mathcal{A}_x$ and $y \in L(\mathcal{A}_x)$. Conversely, $\mathcal{B} \subseteq \mathcal{A}_x$ gives $x \subseteq \bigcap \mathcal{B}$, so $\bigcap \mathcal{B}$ is nonempty and lies in $[\hat{0}, x]$. Both sets have the same order, so $[\hat{0}, x] = L(\mathcal{A}_x)$, a geometric lattice with the rank function $n - \dim y$ by part 1. By @thm:dml-semimodular and @def:mob-graded, each maximal chain of $[\hat{0}, x]$ has the length $n - \dim x$. An interval $[x, y]$ is an interval of the geometric lattice $[\hat{0}, y]$, so it is geometric by @prop:glt-intervals.
3. If $\mathcal{A}$ is central, part 1 applies. Let $L(\mathcal{A})$ be a lattice. Then it has a greatest element $z$, the join of all its elements. Each $H \in \mathcal{A}$ lies in $L(\mathcal{A})$, and $H \le z$ means $z \subseteq H$. So the nonempty set $z$ lies in $\bigcap \mathcal{A}$, and $\mathcal{A}$ is central.
:::

So for every arrangement we call $\rho(x) = n - \dim x$ the *rank* of $x \in L(\mathcal{A})$. If $y$ covers $x$, then $\dim y = \dim x - 1$. The elements of rank $1$ are the hyperplanes of $\mathcal{A}$. Indeed, an element $x = \bigcap \mathcal{B}$ of dimension $n - 1$ with $H \in \mathcal{B}$ is an affine subspace of $H$ of the same dimension, so $x = H$.

## The characteristic polynomial

::: definition def:har-characteristic (Characteristic polynomial) {lean="none: Mathlib has `IncidenceAlgebra.mu` but no characteristic polynomial of an arrangement; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$, and let $\mu(x) = \mu(\hat{0}, x)$ for $x \in L(\mathcal{A})$. The **characteristic polynomial of an arrangement** $\mathcal{A}$ is
$$ \chi(\mathcal{A}, t) = \sum_{x \in L(\mathcal{A})} \mu(x) \, t^{\dim x} . $$ {#eq:har-characteristic}
:::

The term of $\hat{0}$ is $t^n$, and the elements of dimension $n - 1$ are the hyperplanes, each with $\mu = -1$. So $\chi(\mathcal{A}, t)$ is monic of degree $n$, and the coefficient of $t^{n-1}$ is $-\lvert \mathcal{A} \rvert$. The empty arrangement has $\chi(\emptyset, t) = t^n$. The value $\mu(x)$ depends only on $[\hat{0}, x] = L(\mathcal{A}_x)$.

For a central arrangement, @prop:har-geometric gives the link with matroids. Let $\mathcal{A}$ be central of rank $r$, with the vector matroid $M$ of its normal vectors. The isomorphism $x \mapsto \mathcal{A}_x$ keeps $\mu$, and $\dim x = n - r(\mathcal{A}_x)$. With @def:glt-characteristic and $r(M) = r$ this gives
$$ \chi(\mathcal{A}, t) = \sum_{F \in L(M)} \mu(F) \, t^{n - r(F)} = t^{n-r} \, \chi(M, t) . $$ {#eq:har-matroid}

For every arrangement of rank $r$, @prop:har-essential, part 3, gives an isomorphism from $L(\mathcal{A})$ onto $L(\mathcal{A}^{e})$ that lowers each dimension by $n - r$. It keeps $\mu$, so
$$ \chi(\mathcal{A}, t) = t^{n-r} \, \chi(\mathcal{A}^{e}, t) . $$ {#eq:har-essential}
So an arrangement that is not essential has $t^{n-r}$ as a factor of $\chi$, and $n - r$ is the dimension of the common direction $W$.

::: example ex:har-coordinate (The coordinate planes)
Let $\mathcal{A}$ be the arrangement of the planes $x_1 = 0$, $x_2 = 0$ and $x_3 = 0$ in $\mathbb{K}^3$. For $S \subseteq \{1, 2, 3\}$ let $x_S$ be the set of the points with $x_i = 0$ for $i \in S$. These eight sets are nonempty and different, $\dim x_S = 3 - \lvert S \rvert$, and $x_S \le x_T$ exactly when $S \subseteq T$. So $L(\mathcal{A})$ is isomorphic to $B_3$, and $\mu(x_S) = (-1)^{\lvert S \rvert}$ by @thm:mob-boolean. Hence
$$ \chi(\mathcal{A}, t) = t^3 - 3t^2 + 3t - 1 = (t - 1)^3 . $$
The matroid of the normal vectors is the free matroid on three elements, as @eq:har-matroid predicts with $r = n = 3$.
:::

In case 4 of @sec:har-opening, the essential form is the arrangement of the three points $0, 1, 2$ of $\mathbb{R}$, with $\chi = t - 3$. By @eq:har-essential the three lines have $\chi = t(t - 3)$, as the table of @sec:har-opening says.

::: check chk:har-intersections

1. In case 1 of @sec:har-opening, which pairs of elements of $L(\mathcal{A})$ have no upper bound?
2. Let $\mathcal{A}$ be a set of $m$ points of $\mathbb{K}$. Find $L(\mathcal{A})$ and $\chi(\mathcal{A}, t)$.
3. Let $\mathcal{A}$ be central of rank $r$. Show that $t^{n-r}$ divides $\chi(\mathcal{A}, t)$, and that $\chi(\mathcal{A}, 1) = 0$ if $\mathcal{A}$ is not empty.
:::
