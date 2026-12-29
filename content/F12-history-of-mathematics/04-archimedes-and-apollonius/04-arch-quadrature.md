---
title: The quadrature of the parabola
---

Quadrature of the Parabola is a letter to Dositheus. Its preface names the one assumption beyond Euclid that the proof needs. Archimedes states it as a lemma [@heath1897, p. 234]:

> that the excess by which the greater of (two) unequal areas exceeds the less can, by being added to itself, be made to exceed any given finite area.

Archimedes adds that earlier geometers used this lemma to prove that circles are as the squares on their diameters and that a pyramid is a third of its prism. In modern words it is the [[archimedes-axiom|axiom of Archimedes]] (@def:hax-archimedes), the axiom that @lem:eucl-x1 used in Chapter 3.

Archimedes gives the result twice. Proposition 17 finds it by mechanics: "the area of any segment of a parabola is four-thirds of the triangle which has the same base as the segment and equal height" (p. 246). Proposition 24 proves it again by geometry (pp. 251-252). This section follows the proof by geometry. @sec:arch-method treats a mechanical argument, the one of the Method.

## A finite sum

Proposition 23 takes areas $A, B, C, \ldots, Z$, each four times the next. It says that their sum together with a third of the last one is four thirds of the first (p. 249). In modern notation:

::: proposition prop:arch-finite-sum (Quadrature of the Parabola, Proposition 23) {lean="none: an identity of finite sums of rational numbers, which the text proves by induction"}
For every real number $a$ and every $n \ge 0$,
$$ \sum_{k=0}^{n} \frac{a}{4^k} + \frac13 \cdot \frac{a}{4^n} = \frac43\, a. $$ {#eq:arch-finite-sum}
:::

::: proof
For $n = 0$ the left side is $a + a/3 = 4a/3$. Put $t = a/4^n$. The step from $n$ to $n + 1$ replaces the term $t/3$ by $t/4 + t/12$, and these are equal. So the left side does not change with $n$.
:::

Archimedes argues in the same spirit (p. 250). He puts $b = B/3$, $c = C/3$, and so on. Then $B + b = A/3$, $C + c = B/3$, and so on, because each area is four times the next. He adds these equations and cancels the common terms.

## The segment

@fig:arch-parabola-segment shows the construction. Inscribe in the segment the triangle $QPq$ of @sec:arch-opening. The two pieces of the segment left over are again segments, on the chords $QP$ and $Pq$. Inscribe a triangle in each of them, and go on. The proof needs three facts. We prove them for $y = x^2$, and then we pass to any parabola.

1. The triangle on the chord over $[a, b]$ has area $T = (b - a)^3/8$. This is the computation of @sec:arch-opening.
2. The two triangles of the next step together have area $T/4$. Each of them has a chord of width $(b - a)/2$, so by fact 1 each has area $T/8$.
3. The triangle is more than half of its segment. The parabola lies above its tangent at $P$, since $x^2 - (2mx - m^2) = (x - m)^2$. So the segment lies inside the parallelogram between the chord and this tangent, over $[a, b]$. Its vertical side is $(b - a)^2/4$, so its area is $(b - a)^3/4 = 2T$. The parabola touches the tangent at $P$ only, so the segment has area less than $2T$.

::: theorem thm:arch-parabola (Quadrature of the Parabola, Proposition 24) {lean="none: the theorem compares an area with an area by two contradictions, and its modern form is an integral"}
Let $S$ be the area of a segment of a parabola, and let $T$ be the area of the triangle with the same base and the same height. Then $S = \frac43 T$.
:::

::: proof
First let the parabola be $y = x^2$. After $k$ rounds of the construction the inscribed polygon has the area
$$ \Pi_k = T\Big(1 + \frac14 + \cdots + \frac{1}{4^k}\Big) = \frac43 T - \frac13 \cdot \frac{T}{4^k}, $$
by fact 2 and @prop:arch-finite-sum. Put $K = \frac43 T$, so that $\Pi_k < K$ for every $k$. Let $R_k = S - \Pi_k$ be the sum of the small segments left over after round $k$. Round $k + 1$ takes from each of them its triangle, which is more than half of it by fact 3. So $2R_{k+1} < R_k$.

Suppose $S > K$. By @lem:eucl-x1 there is a $k$ with $R_k < S - K$. Then $\Pi_k > K$, which is impossible.

Suppose $S < K$. The numbers $a_k = T/(3 \cdot 4^k)$ satisfy $2a_{k+1} < a_k$, so @lem:eucl-x1 gives a $k$ with $a_k < K - S$. Then $\Pi_k > S$. But the polygon lies inside the segment, so $\Pi_k < S$. This is also impossible, and so $S = K$.

Now let the parabola be any parabola. A rotation and a translation take it to $y = cx^2$ with $c > 0$. The map $(x, y) \mapsto (x, y/c)$ takes this to $y = x^2$ and multiplies every area by $1/c$. These maps take chords to chords and tangents to tangents, and they keep parallel lines parallel. So they take the vertex of the segment, where the tangent is parallel to the chord, to the vertex of the image segment, and the triangle to the triangle. The ratio $S/T$ does not change, so $S = \frac43 T$ for every parabola.
:::

::: example ex:arch-segment-unit (The segment under $y = 1$)
For $y = x^2$ and the chord on $y = 1$ we have $T = 1$ and $K = 4/3$. The polygons have the areas $\Pi_0 = 1$, $\Pi_1 = 1.25$ and $\Pi_2 = 1.3125$. What is left is $1/3$, $1/12$ and $1/48$, and each remainder is a quarter of the one before. The program in examples/F12/archimedes computes the polygons by the finite sums and compares them with the integral.
:::

## What the restatement loses

A modern reader writes the series $\sum_{k \ge 0} T/4^k$ and sums it by the [[geometric-series|geometric series]] with ratio $1/4$ (@prop:ser-geometric): $T/(1 - 1/4) = \frac43 T$. Archimedes writes no infinite sum. Proposition 23 is a finite identity, with the remainder $\frac13 Z$ written out. The proof needs no limit and no real number $S$ defined as a limit. It needs only that the polygon falls short of $K$ by a known amount, and the axiom of the preface.

The series adds something, too. It states that the polygons tend to the segment, and it gives the value at once. But it hides the two cases that Archimedes proves, and it assumes that the area of the segment is a real number. For Archimedes the segment is a magnitude, given with the figure, and the question is only to which other magnitude it is equal.

::: check chk:arch-quadrature

1. Check @eq:arch-finite-sum for $a = 48$ and $n = 2$.
2. In the proof of @thm:arch-parabola, where is fact 3 used, and where is fact 2 used?
3. Why does the second case need the polygon to lie inside the segment?
:::
