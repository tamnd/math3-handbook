---
title: Curves on a surface
---

In this chapter $S$ is a compact connected oriented surface, perhaps with boundary, together with a finite set $P$ of marked points in its interior. $S_g$ is the closed surface of genus $g$ without marked points, and $S_{g,n}$ is the same surface with $n$ marked points.

A curve is the image of an injective continuous map $S^1 \to S'$, where $S'$ is $S$ without $\partial S$ and $P$. It has no direction, unless we call it oriented. A curve is *trivial* if it bounds a disc in $S$ with at most one marked point. It is *peripheral* if it bounds an annulus without marked points together with a circle of $\partial S$. All other curves are *essential*. A curve is separating if it cuts $S$ into two pieces (@fig:mcgs-curves).

::: figure fig:mcgs-curves {fig=g17-mcgs-curves width=0.95}
Curves on the surface of genus $2$. The curve $s$ separates, with a torus with one hole on each side. The other curves do not separate, and the disjoint curves $b_1, b_2, c_1$ cut the surface into two spheres with three holes.
:::

::: definition def:mcgs-isotopy (Isotopy of curves)
An **isotopy of curves** from $a$ to $a'$ is a continuous family of curves $a_s$, $0 \leq s \leq 1$, in $S'$ with $a_0 = a$ and $a_1 = a'$. If there is one, $a$ and $a'$ are isotopic. An isotopy of the surface is a continuous family of homeomorphisms $f_s \colon S \to S$ that fix each point of $\partial S$ and $P$.
:::

A homotopy may let a curve cross itself on the way. On surfaces this makes no difference, but we do not give the long proofs.

::: theorem thm:mcgs-homotopy-isotopy (Homotopy and isotopy, stated) {lean="none: not in Mathlib"}
1. Two nontrivial curves that are homotopic in $S'$ are isotopic. The same holds for two embedded arcs with the same ends in $\partial S$ and with the interior in $S'$, if the ends stay fixed.
2. A curve that is homotopic to a point in $S'$ bounds a disc without marked points. Two disjoint nontrivial curves that are isotopic bound an annulus without marked points.
3. For an isotopy $a_s$ of curves, or of arcs with fixed ends, there is an isotopy $f_s$ of the surface with $f_0 = \mathrm{id}$ and $f_s(a_0) = a_s$.
:::

The first two facts are due to Baer [@baer1928], and Epstein proved them without assumptions on smoothness [@epstein1966; @farbmargalit2012].

## The number of crossings

Two curves are transverse if they meet in finitely many points and cross there. A small isotopy makes any two curves transverse.

::: definition def:mcgs-intersection (Geometric intersection number)
The **geometric intersection number** $i(a, b)$ of two curves is the smallest number of crossings of transverse curves $a'$ and $b'$ that are isotopic to $a$ and $b$.
:::

By part 3 of the theorem it is enough to move $a$. A parallel copy of $a$ shows that $i(a, a) = 0$. A *bigon* of $a$ and $b$ is a closed disc in $S$ without marked points, bounded by one arc of $a$ and one arc of $b$ that meet only in their ends (@fig:mcgs-bigon). We call $a$ and $b$ *tight* if they are transverse and have no bigon.

::: figure fig:mcgs-bigon {fig=g17-mcgs-bigon width=0.95}
(a) The curves $a$ and $b$ cross in four points, and the shaded disc is a bigon. (b) Here $a$ is pushed across it, and two crossings remain. (c) The disc between the two arcs contains a marked point, so it is not a bigon.
:::

::: theorem thm:mcgs-bigon (The bigon criterion) {lean="none: not in Mathlib"}
Transverse curves $a$ and $b$ have $i(a, b)$ crossings if and only if they are tight. In this case each closed curve that is homotopic to $a$ in $S'$, even if it crosses itself, meets $b$ at least $i(a, b)$ times.
:::

The proof of this **bigon criterion** uses the universal cover of $S'$, which is a plane if $S'$ is not a sphere. A nontrivial curve has infinite order in $\pi_1(S')$. So its lifts are disjoint lines, and each cuts the plane into two sides.

::: proof
*Plan.* A bigon can be removed. For the converse we show that lifts of tight curves meet at most once, and we count in an annulus.

*If there is a bigon*, choose one, $D$, that contains no smaller one. An arc of $a$ or $b$ in the interior of $D$ would cut off a smaller bigon. So we can push the side of $D$ on $a$ across $D$. This removes two crossings and makes no new one.

*If $a$ or $b$ is trivial, say $a$, and they are tight*, the curves are disjoint. Otherwise arcs of $b$ cut the disc of $a$ into pieces, and at least two pieces are bounded by one arc of each curve. One of them has no marked point, so it is a bigon.

*Lifts of tight nontrivial curves meet at most once.* Suppose that a lift of $a$ and a lift of $b$ meet twice. Then there is a disc $D$ in the plane bounded by an arc $\alpha$ of a lift of $a$ and an arc $\beta$ of a lift of $b$. Choose $D$ with as few crossings of lifts in it as possible. As before, no lift meets its interior or crosses a side between the corners. We show that the covering map $p$ is injective on $D$. Then $p(D)$ is a bigon, a contradiction.

Let $g \neq 1$ be a deck transformation. The interiors of $D$ and $gD$ are pieces of the plane cut along all lifts, so they are equal or disjoint. If they are equal, $g$ has a fixed point in $D$ by @thm:fgrp-brouwer, but it has none. So they are disjoint. Now let $x$ and $gx$ lie in $\alpha$. Then $g$ keeps the line that contains $\alpha$ and moves its points all in one direction. So a corner of $D$ or $gD$ lies inside $g\alpha$ or $\alpha$, or $g$ sends one corner of $D$ to the other one. The first is impossible, because no lift crosses there. The second is too: if we give directions to $a$ and $b$, the crossings at the two corners have opposite signs, and $g$ keeps signs. The same holds for $\beta$. If $x \in \alpha$ and $gx \in \beta$, both are corners, and this is excluded above. Hence $p$ is injective on $D$.

*Counting.* Let $A_a \to S'$ be the covering that belongs to the subgroup of $\pi_1(S')$ generated by $a$. It is an open annulus, and $a$ lifts to its core $\hat a$. In the plane the preimage of $\hat a$ is one line $\tilde a$. A component $\hat b$ of the preimage of $b$ lifts to a line that meets $\tilde a$ at most once. If $\hat b$ is closed, a translation keeps this line and $\tilde a$, so one crossing would give infinitely many, and there is none. If $\hat b$ is a line that crosses $\hat a$, it crosses once, so it joins the two ends of $A_a$. The crossings of $a$ and $b$ correspond to those on $\hat a$. So $|a \cap b|$ components join the two ends. If $a'$ is homotopic to $a$, the homotopy lifts, and $a'$ has a closed lift that is homotopic to $\hat a$. It meets each of these components. So $|a' \cap b| \geq |a \cap b|$.
:::

::: lemma lem:mcgs-tight-family (Tight families) {lean="none: not in Mathlib"}
Finitely many curves can be moved by isotopies so that each two of them are tight. If some of them are pairwise tight at the start, these need not move.
:::

::: proof
Make the curves transverse, with no point on three of them. If there are bigons, let $D$ be one that contains no other. A third curve runs through $D$ in arcs from one side to the other, since other arcs would cut off smaller bigons. Push a side of $D$ that may move across $D$. Then the two curves of $D$ lose two crossings, and the numbers of crossings with other curves do not change. So the process ends.
:::

Let $X$ be a piece of $S$ cut along a nontrivial curve $c$. Two curves that are tight in $X$ are tight in $S$ too, since a bigon does not contain the nontrivial curve $c$.

## Curves on the torus

Let $\mathbb{T} = \mathbb{R}^2/\mathbb{Z}^2$. We write points as columns $\binom uv$ and draw $u$ upwards and $v$ to the right. Let $a$ be the oriented curve that goes up, and $b$ the one that goes to the right. In $H_1(\mathbb{T}) = \mathbb{Z}^2$ we have $a = \binom10$ and $b = \binom01$. For $\gcd(p, q) = 1$ a line with the direction $\binom pq$ gives a curve in $\mathbb{T}$ of slope $\frac pq$: it rises by $p$ while it runs to the right by $q$. So $a$ has slope $\frac10$ and $b$ has slope $\frac01$.

The algebraic intersection number $x \cdot y$ of two oriented transverse curves counts each crossing with $+1$ if $y$ crosses $x$ from right to left, and with $-1$ otherwise. It depends only on the homology classes, and it is bilinear with $y \cdot x = -x \cdot y$. So $b \cdot a = 1$ and
$$ \binom pq \cdot \binom rs = qr - ps . $$ {#eq:mcgs-algebraic}
The corners of a bigon have opposite signs. So transverse curves whose crossings all have the same sign are tight.

::: proposition prop:mcgs-torus-curves (Curves on the torus) {lean="none: not in Mathlib"}
Let $S$ be $\mathbb{T}$, without marked points or with the marked point $0$. Each nontrivial curve is isotopic to a curve of slope $\frac pq$ for exactly one pair $\pm\binom pq$ with $\gcd(p, q) = 1$. For the slopes $\frac pq$ and $\frac rs$ we have $i = |ps - qr|$.
:::

::: proof
*Without marked points.* Let $c$ be nontrivial. If $c$ separated $\mathbb{T}$, one piece would have genus $0$ and one boundary circle, so it would be a disc. Hence some curve crosses $c$ once, and the class $\binom pq$ of $c$ has $\gcd(p, q) = 1$. Let $c'$ be the curve of slope $\frac pq$, tight with $c$. Suppose that they meet. Since $c \cdot c' = 0$, two consecutive crossings along $c$ have opposite signs. The arc of $c$ between them leaves $c'$ and comes back on the same side. But $\mathbb{T}$ cut along $c'$ is an annulus, and there such an arc cuts off a disc. This is a bigon, a contradiction. So $c$ lies in this annulus and is not trivial, and $c$ and $c'$ are isotopic.

*With the marked point.* A nontrivial curve $c$ is also nontrivial in $\mathbb{T}$. Let $f_t$ be an isotopy of $\mathbb{T}$ that moves $c$ to a line curve. Then $f_t(x) - f_t(0)$ defines an isotopy that fixes $0$, and it moves $c$ to a parallel line curve. Two parallel line curves that avoid $0$ are isotopic on the side where $0$ does not lie.

*Crossings.* All crossings of two line curves have the same sign. So these curves are tight, and their number of crossings is the absolute value of @eq:mcgs-algebraic.
:::

::: example ex:mcgs-slopes (Three slopes)
The slopes $\frac10$ and $\frac21$ give $i = 1$. For $\frac10$ and $\frac35$ we get $5$, and for $\frac21$ and $\frac35$ we get $|2 \cdot 5 - 1 \cdot 3| = 7$ (@fig:mcgs-torus).
:::

::: figure fig:mcgs-torus {fig=g17-mcgs-torus width=0.9}
The torus as a square with opposite sides glued. (a) The curves $a$ and $b$. (b) The curves of slope $\frac21$ and $\frac35$ with their $7$ crossings, all with the same sign.
:::

::: check chk:mcgs-curves
1. How many crossings has a curve of slope $\frac{3}{2}$ at least with $a$, and with $b$?
2. Which curves on the sphere with three marked points are essential?
:::
