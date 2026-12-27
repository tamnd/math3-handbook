---
title: Analytic sets and germs
---

A set of zeros in an open set $\Omega$ needs its equations near each point of $\Omega$. The equations may change from point to point.

::: definition def:aset-analytic (Analytic set) {lean="none: Mathlib has no analytic subsets of complex space"}
Let $\Omega \subseteq \mathbb{C}^n$ be open. A subset $A \subseteq \Omega$ is a **complex analytic set** in $\Omega$ if each point $a \in \Omega$ has an open neighborhood $U \subseteq \Omega$ with finitely many functions $f_1, \dots, f_m \in \mathcal{O}(U)$ such that
$$ A \cap U = \{z \in U : f_1(z) = \dots = f_m(z) = 0\} . $$ {#eq:aset-local-equations}
:::

From now on we say *analytic set*. The books on descriptive set theory use these words for something else, for the continuous images of Borel sets.

The point $a$ runs through $\Omega$ and not only through $A$. So $A$ is closed in $\Omega$: for $a \notin A$ one of the $f_j$ is not $0$ at $a$, and it is not $0$ near $a$. The set $\{(z, 0) : |z| < 1\}$ is analytic in the open set $|z| < 1$ of $\mathbb{C}^2$. It is not analytic in $\mathbb{C}^2$, since it is not closed there. The sets $\emptyset$ and $\Omega$ are analytic, with the functions $1$ and $0$.

For finite unions and intersections we take products and collections of equations: if $A \cap U$ is given by the $f_i$ and $B \cap U$ by the $g_j$, then all $f_ig_j$ together give $(A \cup B) \cap U$. The common zeros of infinitely many functions in $\mathcal{O}(\Omega)$ are an analytic set too, by @cor:wprp-families. For infinite intersections of analytic sets see @exr:aset-intersection. Biholomorphic maps take analytic sets to analytic sets.

## Germs of sets and their ideals

Two subsets of $\mathbb{C}^n$ have the same *germ* at $x$ if they agree in a neighborhood of $x$. We write $A_x$ for the germ of $A$ at $x$. For germs the words union, intersection and inclusion make sense. In this chapter a germ $A_x$ is always the germ of an analytic set in some neighborhood of $x$. The germ is empty if $x \notin A$. We put

$$ \mathcal{I}(A_x) = \{f \in \mathcal{O}_{n, x} : f = 0 \text{ on } A \text{ near } x\} . $$ {#eq:aset-ideal}

This is an ideal. It is the whole ring exactly if $A_x$ is empty. In the other direction, let $I \subseteq \mathcal{O}_{n, x}$ be an ideal. By @thm:wprp-noetherian it has finitely many generators $f_1, \dots, f_m$. Let $\mathcal{V}(I)$ be the germ at $x$ of the set $f_1 = \dots = f_m = 0$. Other generators are combinations of these near $x$, and conversely, so they give the same germ. All other elements of $I$ vanish on this germ.

::: lemma lem:aset-dictionary (Germs and ideals) {lean="none: rests on thm:wprp-noetherian"}
Let $A_x, B_x$ be germs of analytic sets, and let $I, J \subseteq \mathcal{O}_{n, x}$ be ideals.

1. $\mathcal{V}(\mathcal{I}(A_x)) = A_x$. So $A_x \subseteq B_x$ holds exactly if $\mathcal{I}(B_x) \subseteq \mathcal{I}(A_x)$.
2. $\mathcal{I}(A_x \cup B_x) = \mathcal{I}(A_x) \cap \mathcal{I}(B_x)$.
3. $\mathcal{V}(I + J) = \mathcal{V}(I) \cap \mathcal{V}(J)$ and $\mathcal{V}(I \cap J) = \mathcal{V}(IJ) = \mathcal{V}(I) \cup \mathcal{V}(J)$.
4. $\sqrt{I} \subseteq \mathcal{I}(\mathcal{V}(I))$, and $\mathcal{V}(\sqrt{I}) = \mathcal{V}(I)$.
:::

::: proof
1. By definition $A_x = \mathcal{V}(I)$ for some ideal $I$, and $I \subseteq \mathcal{I}(A_x)$. So $\mathcal{V}(\mathcal{I}(A_x)) \subseteq \mathcal{V}(I) = A_x$. The other inclusion holds since finitely many generators of $\mathcal{I}(A_x)$ vanish on $A$ near $x$. If $\mathcal{I}(B_x) \subseteq \mathcal{I}(A_x)$, then $A_x = \mathcal{V}(\mathcal{I}(A_x)) \subseteq \mathcal{V}(\mathcal{I}(B_x)) = B_x$. The converse holds by the definition @eq:aset-ideal.
2. A germ vanishes on a union exactly if it vanishes on both parts.
3. Generators of $I$ and $J$ together generate $I + J$. This gives the first formula. From $IJ \subseteq I \cap J \subseteq I$ we get $\mathcal{V}(I) \cup \mathcal{V}(J) \subseteq \mathcal{V}(I \cap J) \subseteq \mathcal{V}(IJ)$. The products of the generators generate $IJ$, so $\mathcal{V}(IJ) = \mathcal{V}(I) \cup \mathcal{V}(J)$.
4. If $f^N \in I$, then $f^N = 0$ on $\mathcal{V}(I)$, so $f = 0$ there. This is the inclusion, and it gives $\mathcal{V}(I) \subseteq \mathcal{V}(\sqrt{I})$. The other inclusion follows from $I \subseteq \sqrt{I}$.
:::

In part 4 the inclusion is an equality. This is the theorem of @sec:aset-nullstellensatz, and it needs all the work of @sec:aset-parametrization.

::: definition def:aset-irreducible (Irreducible germ) {lean="none: rests on def:aset-analytic"}
Let $A_x$ be a germ of an analytic set that is not empty. It is *reducible* if $A_x = B_x \cup C_x$ with germs of analytic sets $B_x \ne A_x$ and $C_x \ne A_x$. Otherwise it is an **irreducible germ of an analytic set**.
:::

::: proposition prop:aset-components (Irreducible components of a germ) {lean="none: rests on thm:wprp-noetherian"}
Let $A_x$ be a germ of an analytic set that is not empty.

1. $A_x$ is irreducible exactly if $\mathcal{I}(A_x)$ is a prime ideal.
2. $A_x = A^1 \cup \dots \cup A^s$ with irreducible germs $A^i$, none of which contains another. The germs $A^i$ are unique up to their order.
:::

::: proof
1. Let $\mathcal{I}(A_x)$ be prime and $A_x = B_x \cup C_x$ with $B_x, C_x \ne A_x$. By @lem:aset-dictionary there are $f \in \mathcal{I}(B_x)$ and $g \in \mathcal{I}(C_x)$ that are not in $\mathcal{I}(A_x)$. But $fg$ vanishes on $A_x$, a contradiction. Conversely let $A_x$ be irreducible and $fg \in \mathcal{I}(A_x)$. Then $A_x$ is the union of $A_x \cap \mathcal{V}(f)$ and $A_x \cap \mathcal{V}(g)$. So it is one of the two, and $f$ or $g$ is in $\mathcal{I}(A_x)$. The germ is not empty, so $1 \notin \mathcal{I}(A_x)$.
2. *Existence.* Suppose that $A_x$ is not a finite union of irreducible germs. Then it is reducible, $A_x = B_x \cup C_x$, and one of the parts is not such a union, and it is smaller. We repeat this and get an infinite sequence of germs, each smaller than the one before. Their ideals form an infinite increasing sequence of ideals, and @thm:wprp-noetherian excludes this. In a finite union we leave out each germ that is in another one. *Uniqueness.* Let $A_x = B^1 \cup \dots \cup B^r$ be a second such union. Then $A^i$ is the union of the germs $A^i \cap B^j$, so $A^i \subseteq B^j$ for some $j$. In the same way $B^j \subseteq A^l$ for some $l$. So $A^i \subseteq A^l$, hence $l = i$ and $A^i = B^j$.
:::

The $A^i$ are the *irreducible components* of $A_x$. They depend on the point $x$, as @fig:aset-germs shows.

::: figure fig:aset-germs {fig=n15-aset-germs width=1.0 panels=2}
The real points of $(w^2 - z^3)(z - 1) = 0$ and three small discs around points of the set. The germs at the three points are different: a cusp, a cross and a piece of a smooth curve.
:::

::: example ex:aset-germs (Three germs of one set)
Let $A$ be the set $(w^2 - z^3)(z - 1) = 0$ in $\mathbb{C}^2$. @fig:aset-germs shows its real points.

*At $0$* the set is the cusp $w^2 = z^3$. By @eq:aset-cusp a germ $f$ is in $\mathcal{I}(A_0)$ exactly if $f(t^2, t^3) = 0$. So $\mathcal{I}(A_0)$ is the kernel of the ring homomorphism $\mathcal{O}_2 \to \mathcal{O}_1$, $f \mapsto f(t^2, t^3)$. The ring $\mathcal{O}_1$ has no zero divisors, so the kernel is a prime ideal. The germ is irreducible.

*At $(1, 1)$* the set is the union of the line $z = 1$ and the graph $w = z^{3/2}$, where $z^{3/2}$ is the branch with the value $1$ at $1$. The germ has two components.

*At $(\frac14, \frac18)$* the set is the graph $w = z^{3/2}$. A germ $f$ is in the ideal exactly if $f(z, z^{3/2}) = 0$. So the ideal is prime, again as a kernel. The germ is irreducible.
:::

## Regular points

::: definition def:aset-regular (Regular point) {lean="none: rests on def:hsev-submanifold"}
Let $A$ be an analytic set in $\Omega$. A point $x \in A$ is a **regular point of an analytic set**, here of $A$, if $x$ has an open neighborhood $U \subseteq \Omega$ such that $A \cap U$ is a complex submanifold of dimension $k$ for some $k \ge 0$. The other points of $A$ are *singular*. We write $\operatorname{Reg} A$ and $\operatorname{Sing} A$ for the two sets.
:::

The set $\operatorname{Reg} A$ is open in $A$. In @fig:aset-germs the singular points are $0$ and the two points $(1, \pm 1)$.

The number $k$ depends only on $A$ and $x$. By @prop:hsev-equations and @thm:hsev-inverse there are coordinates $\zeta_1, \dots, \zeta_n$ near $x$, with value $0$ at $x$, such that $A$ is near $x$ the set $\zeta_{k + 1} = \dots = \zeta_n = 0$. A power series vanishes on this set exactly if each of its terms contains one of $\zeta_{k + 1}, \dots, \zeta_n$. So

$$ \mathcal{I}(A_x) = (\zeta_{k + 1}, \dots, \zeta_n) , \qquad \mathcal{O}_{n, x}/\mathcal{I}(A_x) \cong \mathcal{O}_k . $$ {#eq:aset-regular-ideal}

By @cor:wprp-dimension the ring $\mathcal{O}_k$ has the [[krull-dimension|dimension]] $k$. This determines $k$, and it is a hint for the definition of dimension at singular points. The formula also shows that the germ at a regular point is irreducible: $\mathcal{O}_k$ has no zero divisors.

The identity theorem has a form for analytic sets. We use it in almost each proof below.

::: lemma lem:aset-identity (Identity theorem on submanifolds) {lean="none: rests on thm:hsev-identity"}
Let $B$ be an analytic set in $\Omega$, and let $M \subseteq \Omega$ be a connected complex submanifold, not necessarily closed in $\Omega$. If $B$ contains a non-empty open subset of $M$, then $M \subseteq B$.
:::

::: proof
Let $M_1$ be the set of all points of $M$ that have a neighborhood in $M$ inside $B$. It is open and not empty. Let $y \in M$ be in the closure of $M_1$. Near $y$ the set $B$ is given by equations $f_1 = \dots = f_m = 0$. Let $\varphi : G \to M$ be a holomorphic parametrization of a neighborhood of $y$ in $M$, with a small ball $G$. The functions $f_j \circ \varphi$ vanish on a non-empty open subset of $G$, so by @thm:hsev-identity they vanish on $G$. Hence $y \in M_1$. So $M_1$ is closed in $M$, and $M_1 = M$ since $M$ is connected.
:::

Take $M = \Omega$ connected. An analytic set in a domain $\Omega$ that contains a ball is all of $\Omega$.

::: check chk:aset-definition
1. Let $A = \{(\frac1m, 0) : m = 1, 2, \dots\}$. Show that $A$ is analytic in $\{(z, w) : z \ne 0\}$. Is $A \cup \{0\}$ analytic in $\mathbb{C}^2$?
2. Find the irreducible components of the germ at $0$ of $w(z^2 - w^3) = 0$. What is the component that is a regular germ?
:::
