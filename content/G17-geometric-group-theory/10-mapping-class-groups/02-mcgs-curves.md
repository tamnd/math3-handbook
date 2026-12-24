---
title: Curves on a surface
---

In this chapter $S$ is a compact connected oriented surface, perhaps with boundary, together with a finite set $P$ of marked points in its interior. $S_g$ is the closed surface of genus $g$ without marked points, and $S_{g,n}$ is the same surface with $n$ marked points. By @thm:cw-classification each closed oriented surface is one of these. A marked point is a place that curves must avoid.

A curve is the image of an injective continuous map $S^1 \to S \setminus (\partial S \cup P)$. It has no direction, unless we say that it is oriented. A curve is *trivial* if it bounds a disc in $S$ that contains at most one marked point. It is *peripheral* if it bounds an annulus without marked points together with a circle of $\partial S$. A curve that is neither trivial nor peripheral is *essential*. A curve is separating if $S$ falls into two pieces when we cut along it (@fig:mcgs-curves).

::: figure fig:mcgs-curves {fig=g17-mcgs-curves width=0.95}
Curves on the surface of genus $2$. The curves $a_1, b_1, b_2, c_1$ do not separate. The curve $s$ separates, with a torus with one hole on each side. The curves $b_1, b_2, c_1$ are disjoint, and they cut the surface into two spheres with three holes.
:::

::: definition def:mcgs-isotopy (Isotopy of curves)
An **isotopy of curves** from $a$ to $a'$ is a continuous family of curves $a_s$, $0 \leq s \leq 1$, in $S \setminus (\partial S \cup P)$ with $a_0 = a$ and $a_1 = a'$. If there is one, $a$ and $a'$ are isotopic. An isotopy of the surface is a continuous family of homeomorphisms $f_s \colon S \to S$ that fix $\partial S$ and $P$ pointwise.
:::

A homotopy may let a curve cross itself on the way, an isotopy may not. For the curves of a surface this makes no difference. We need the following facts, whose proofs belong to the topology of surfaces and take many pages.

::: theorem thm:mcgs-homotopy-isotopy (Homotopy and isotopy) {lean="none: isotopies of curves on surfaces are not in Mathlib"}
1. Two nontrivial curves that are homotopic in $S \setminus (\partial S \cup P)$ are isotopic. The same holds for two embedded arcs with the same end points in $\partial S$ and with the interior in $S \setminus (\partial S \cup P)$, if the ends stay fixed.
2. A curve that is homotopic to a point in $S \setminus P$ bounds a disc without marked points. Two disjoint nontrivial curves that are isotopic bound an annulus without marked points.
3. If $a_s$ is an isotopy of curves or of arcs, there is an isotopy $f_s$ of the surface with $f_0 = \mathrm{id}$ and $f_s(a_0) = a_s$.
4. Two homeomorphisms of $S$ that keep the orientation, are equal on $\partial S$ and are homotopic by maps that are constant on $\partial S$ and send only $P$ to $P$, are isotopic by such maps.
:::

The first two facts are due to Baer [@baer1928], and Epstein gave proofs without assumptions on smoothness [@epstein1966]. You find proofs in Farb and Margalit [@farbmargalit2012]. The orientation matters in part 4: on the disc without fixed boundary, or on the annulus, a reflection can be homotopic to the identity.

## The number of crossings

Two curves are transverse if they meet in finitely many points and cross there. A small isotopy makes any two curves transverse.

::: definition def:mcgs-intersection (Geometric intersection number)
The **geometric intersection number** $i(a, b)$ of two curves is the smallest number of points in $a' \cap b'$, where $a'$ is isotopic to $a$, $b'$ is isotopic to $b$, and both are transverse.
:::

By part 3 of @thm:mcgs-homotopy-isotopy it is enough to move $a$ and to keep $b$. If $a$ and $b$ are isotopic, $i(a, b) = 0$, because the two sides of an annulus around $a$ are isotopic to $a$. How do we see that a given picture has the smallest number of crossings? A *bigon* of $a$ and $b$ is a closed disc in $S$ without marked points whose boundary consists of one arc of $a$ and one arc of $b$ that meet only in their two ends (@fig:mcgs-bigon). If there is a bigon, we can push $a$ across it. We call $a$ and $b$ *tight* if they are transverse and have no bigon.

::: figure fig:mcgs-bigon {fig=g17-mcgs-bigon width=0.95}
Left: the curves $a$ and $b$ cross in four points, and the shaded disc is a bigon. Middle: $a$ is pushed across it, and two crossings remain. Right: the disc between the two arcs contains a marked point, so it is not a bigon.
:::

::: theorem thm:mcgs-bigon (The bigon criterion) {lean="none: curves on surfaces are not in Mathlib"}
Transverse curves $a$ and $b$ have $i(a, b)$ crossings if and only if they are tight. In this case each curve that is homotopic to $a$ in $S \setminus (\partial S \cup P)$, even with crossings with itself, meets $b$ at least $i(a, b)$ times.
:::

This is the **bigon criterion**. For the proof we look at the universal cover of $S' = S \setminus (\partial S \cup P)$. If $S'$ is not a sphere, the universal cover is homeomorphic to the plane. A nontrivial curve in $S'$ has infinite order in $\pi_1(S')$, by part 2 of @thm:mcgs-homotopy-isotopy and since $\pi_1(S')$ is torsion-free. So its preimage consists of disjoint lines, its lifts, and each of them is closed in the plane and cuts it into two sides.

::: proof
*Plan.* A bigon can be removed, which gives one direction. For the other one we show that in the universal cover the lifts of tight curves meet at most once. Then we count in an annulus.

*If there is a bigon.* Choose a bigon $D$ that contains no smaller one. If an arc of $a$ ran through the interior of $D$, it would enter and leave through the side on $b$, and it would cut off a smaller bigon. The same holds for $b$. So the interior of $D$ meets neither curve. We push the side of $D$ on $a$ across $D$ by an isotopy. This removes two crossings and makes no new one, so $a$ and $b$ had more than $i(a, b)$ crossings.

*If $a$ is trivial and there is a crossing.* Let $\Delta$ be the disc of $a$. The curve $b$ cuts $\Delta$ into at least two pieces, and at least two of them are bounded by only one arc of $b$ and one arc of $a$. One of these two contains no marked point, so it is a bigon. Hence tight curves are disjoint if one of them is trivial, and the theorem holds. (If $S'$ is a sphere, all curves are trivial.)

*Lifts of tight curves meet at most once.* Let both curves be nontrivial and tight. Suppose that a lift of $a$ and a lift of $b$ meet twice. Then there are discs in the plane bounded by one arc $\alpha$ of a lift of $a$ and one arc $\beta$ of a lift of $b$. Choose such a disc $D$ with the smallest number of crossings of lifts in it. As before, no lift meets the interior of $D$, and none crosses $\alpha$ or $\beta$ between the corners. We show that the covering map $p$ is injective on $D$. Then $p(D)$ is a bigon, against the assumption.

Let $g \neq 1$ be a deck transformation. The interiors of $D$ and $gD$ are pieces of the plane cut along all lifts, so they are equal or disjoint. If they are equal, $g$ has a fixed point in the closed disc $D$ by Brouwer's theorem, but it has none. So they are disjoint, and $p$ is injective in the interior of $D$. Now let $x$ and $gx$ both lie in $\alpha$. Then $g$ keeps the lift that contains $\alpha$, and it moves the points of this line all in one direction. So a corner of $D$ or of $gD$ lies inside the other arc, or one corner $v'$ of $D$ goes to the other corner $v$. The first is impossible, because no lift crosses there. The second is impossible too: if we give directions to $a$ and $b$, the crossings at $v$ and $v'$ have opposite signs, and $g$ keeps signs. The same holds for $\beta$. A point inside $\alpha$ does not go to a point of $\beta$, because it is no crossing. Hence $p$ is injective on $D$.

*Counting in an annulus.* Let $q \colon A_a \to S'$ be the covering that belongs to the subgroup of $\pi_1(S')$ generated by $a$. Then $A_a$ is an open annulus, and $a$ lifts to a closed curve $\hat a$, its core. In the plane, the preimage of $\hat a$ is one line $\tilde a$. Let $\hat b$ be a component of $q^{-1}(b)$. It lifts to a line $\tilde b$ that meets $\tilde a$ at most once. If $\hat b$ is a closed curve, a translation keeps $\tilde b$ and $\tilde a$, so one crossing would give infinitely many, and there is none. If $\hat b$ is a line that crosses $\hat a$, it crosses once, so it joins the two ends of the annulus. The points of $\hat a \cap q^{-1}(b)$ correspond to the points of $a \cap b$. So $|a \cap b|$ components of $q^{-1}(b)$ join the two ends. Now let $a'$ be a closed curve homotopic to $a$. The homotopy lifts, and $a'$ gets a closed lift that is homotopic to $\hat a$. This lift meets each line that joins the two ends. So $|a' \cap b| \geq |a \cap b|$.
:::

We often need several curves at once.

::: lemma lem:mcgs-tight-family (Tight families) {lean="none: curves on surfaces are not in Mathlib"}
Finitely many curves can be moved by isotopies so that each two of them are tight. If some of the curves are pairwise tight at the start, these need not move.
:::

::: proof
Make the curves transverse, with no point on three of them. If some pair has a bigon, choose among all bigons of all pairs one, $D$, that contains no other. Let its sides lie on $c$ and $c'$, where $c$ may move. A third curve runs through $D$ in arcs that go from one side to the other, since an arc with both ends on one side would cut off a smaller bigon. Push $c$ across $D$. Then $|c \cap c'|$ falls by $2$, and the numbers of crossings with the other curves do not change. So the process ends. The curves that may stay have no bigons with each other, so each bigon has a side that may move.
:::

Suppose that we cut $S$ along a nontrivial curve $c$, and let $X$ be one of the pieces. Two curves in $X$ that are tight in $X$ are also tight in $S$: a bigon in $S$ that is not in $X$ would contain $c$, but a curve in a disc without marked points is trivial.

## Curves on the torus

Let $\mathbb{T} = \mathbb{R}^2/\mathbb{Z}^2$. We write points as columns $\binom uv$, and we draw $u$ upwards and $v$ to the right. Let $a$ be the oriented curve that goes up, and $b$ the one that goes to the right. The class of a closed curve in $H_1(\mathbb{T}) = \mathbb{Z}^2$ is a column, and $a = \binom10$, $b = \binom01$. A line with the direction $\binom pq$, $\gcd(p, q) = 1$, gives a curve in $\mathbb{T}$, the curve of slope $\frac pq$: it rises by $p$ while it runs to the right by $q$. So $a$ has slope $\frac10$ and $b$ has slope $\frac01$.

On an oriented surface the algebraic intersection number $x \cdot y$ of two oriented transverse curves counts each crossing with a sign: $+1$ if $y$ crosses $x$ from right to left, and $-1$ if it crosses from left to right. It depends only on the homology classes, and it is bilinear with $y \cdot x = -x \cdot y$. So $b \cdot a = 1$ and
$$ \binom pq \cdot \binom rs = qr - ps . $$ {#eq:mcgs-algebraic}
The two corners of a bigon have opposite signs. So two transverse curves whose crossings all have the same sign are tight.

::: proposition prop:mcgs-torus-curves (Curves on the torus) {lean="none: curves on surfaces are not in Mathlib"}
Let $S$ be the torus $\mathbb{T}$, without marked points or with the marked point $0$. Each nontrivial curve is isotopic to a curve of slope $\frac pq$ for exactly one pair $\pm\binom pq$ with $\gcd(p, q) = 1$. For the slopes $\frac pq$ and $\frac rs$
$$ i = |ps - qr| . $$
:::

::: proof
*Without marked points.* Let $c$ be a nontrivial curve. If $c$ separated $\mathbb{T}$, the genera of the two pieces would have the sum $1$. So one piece would have genus $0$ and one boundary circle, and it would be a disc. Hence $\mathbb{T}$ cut along $c$ is connected, and there is a curve that crosses $c$ once. So the class of $c$ is not divisible in $\mathbb{Z}^2$, and it is a column $\binom pq$ with $\gcd(p, q) = 1$. Let $c'$ be the curve of slope $\frac pq$, and move $c$ so that $c$ and $c'$ are tight. Suppose that they meet. We have $c \cdot c' = 0$, so there are two consecutive crossings along $c$ with opposite signs. The arc of $c$ between them leaves $c'$ on one side and comes back on the same side. The torus cut along $c'$ is an annulus, and an arc in it with both ends on the same circle cuts off a disc. This is a bigon, a contradiction. So $c$ lies in this annulus, and it does not bound a disc there. Hence $c$ and $c'$ bound an annulus and are isotopic. The class of $c$ up to sign determines the pair.

*With the marked point.* A nontrivial curve $c$ is also nontrivial in $\mathbb{T}$. Let $f_t$ be an isotopy of $\mathbb{T}$ that moves $c$ to a line curve $c'$. Then $g_t(x) = f_t(x) - f_t(0)$ fixes $0$, and it moves $c$ to a curve parallel to $c'$. Two parallel line curves that avoid $0$ are isotopic in $\mathbb{T} \setminus \{ 0 \}$: move one to the other on the side where $0$ does not lie.

*Crossings.* At all crossings of two line curves of different slopes the sign is the same. So they are tight, and their number is the absolute value of @eq:mcgs-algebraic.
:::

::: example ex:mcgs-slopes (Three slopes)
The slopes $\frac10$, $\frac21$ and $\frac35$ have the numbers
$$ |1 \cdot 1 - 0 \cdot 2| = 1, \qquad |1 \cdot 5 - 0 \cdot 3| = 5, \qquad |2 \cdot 5 - 1 \cdot 3| = 7 . $$
@fig:mcgs-torus shows the second and the third slope on the square with opposite sides glued. You can count the $7$ crossings.
:::

::: figure fig:mcgs-torus {fig=g17-mcgs-torus width=0.9}
The torus as a square with opposite sides glued. Left: the curves $a$ and $b$. Right: the curves of slope $\frac21$ and $\frac35$. They cross in $7$ points, all with the same sign.
:::

::: check chk:mcgs-curves
1. How many crossings has a curve of slope $\frac{3}{2}$ with $a$, and with $b$?
2. Two curves on the torus cross in $4$ points, and $|ps - qr| = 2$. What can you conclude?
3. Which curves on the sphere with three marked points are essential?
:::
