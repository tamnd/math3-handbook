---
title: Generalize to make it easier
---

It sounds wrong, but a more general question is often easier to answer than a special one. Pólya called this the inventor's paradox [@polya2014]. A general statement gives the proof more to work with. In an induction, a stronger statement is a stronger hypothesis for the next step. A general rule can be proved one step at a time, where the special case gives no handle.

## A stronger statement for induction

::: example ex:atk-inverse-squares-weak (A bound that resists induction)
Show that for each $n \ge 1$,
$$ 1 + \frac{1}{4} + \frac{1}{9} + \dots + \frac{1}{n^2} < 2 . $$
:::

Write $s(n)$ for the sum. Try induction. The base case holds: $s(1) = 1 < 2$. For the step, assume $s(n) < 2$. Then $s(n + 1) = s(n) + \frac{1}{(n+1)^2} < 2 + \frac{1}{(n+1)^2}$, and this does not show $s(n + 1) < 2$. The hypothesis $s(n) < 2$ leaves no room: it allows $s(n)$ to be a little under 2, and then any positive term pushes the sum over.

So we need a hypothesis that leaves room for the next term, and the room must shrink as $n$ grows. A statement of the form $s(n) \le 2 - g(n)$, with $g(n) > 0$, would do, if the step works. Try $g(n) = 1/n$. At $n = 1$ it gives the bound $2 - 1 = 1 = s(1)$, so the base case holds with equality, and $g(n)$ goes to 0 as $n$ grows.

::: proposition prop:atk-inverse-squares (A stronger bound)
For each $n \ge 1$,
$$ 1 + \frac{1}{4} + \dots + \frac{1}{n^2} \le 2 - \frac{1}{n} . $$
In particular the sum is less than 2.
:::

::: proof
For $n = 1$ both sides are 1. Assume the bound for $n$. Then
$$ s(n + 1) \le 2 - \frac{1}{n} + \frac{1}{(n+1)^2} , $$
and we want this to be at most $2 - \frac{1}{n+1}$. That is the same as
$$ \frac{1}{(n+1)^2} \le \frac{1}{n} - \frac{1}{n+1} = \frac{1}{n(n+1)} , $$
which holds since $n(n+1) \le (n+1)^2$. So the bound holds for $n + 1$.
:::

::: lean prop:atk-inverse-squares
:::

The stronger statement was easier to prove, because the hypothesis was stronger. @fig:atk-strengthen compares the sums with the bound $2 - 1/n$. Finding the right strengthening takes some trying. Write the step you need, see what it asks of the hypothesis, and choose the hypothesis to fit; here the step needed $\frac{1}{(n+1)^2} \le g(n) - g(n+1)$, and $g(n) = 1/n$ was the simplest choice.

::: figure fig:atk-strengthen {fig=d11-atk-strengthen}
The sums $s(n) = 1 + \frac14 + \dots + \frac{1}{n^2}$, filled dots, and the bound $2 - \frac{1}{n}$, hollow dots. The bound starts equal to the sum and stays above it, with a gap that grows. The dashed line is the height 2, which the weak statement uses.
:::

::: pitfall pit:atk-too-strong
A strengthening can go too far. The bound $s(n) \le 2 - \frac{2}{n}$ is false already for $n = 1$, and $s(n) \le \frac{3}{2} - \frac{1}{2n}$ is true for $n = 1$ and $n = 2$ but false for $n = 3$, where $s(3) \approx 1.361 > 1.333$. Before you try to prove a stronger statement, test it on small cases, as in Section 2.
:::

## The circle, by a general rule

We come back to the circle of the opening figure. To count the regions for $n$ points is hard if we only look at points on a circle. So we ask a more general question: how many regions do any chords make, wherever they are? A chord here is a segment whose two ends lie on the circle. Take any finite set of chords such that no point inside the disc lies on three of them. The answer turns out to need only two numbers: how many chords there are and how many times they cross.

::: lemma lem:atk-chords (Regions from chords)
Draw $m$ chords of a circle, such that no point inside the disc lies on three or more of the chords, and let $c$ be the number of points inside the disc where two chords cross. Then the chords cut the disc into exactly $1 + m + c$ regions.
:::

Check the rule on small cases: one chord gives $1 + 1 + 0 = 2$ regions, two crossing chords give $1 + 2 + 1 = 4$, and two chords that do not cross give $1 + 2 + 0 = 3$. The rule allows any chords, so we can prove it by adding one chord at a time. The special case of $n$ points has no such step.

::: proof
We first describe the regions. The line of a chord meets the disc only in the chord itself, since the ends of the chord are on the circle. So the chord splits the rest of the disc into the two open sides of its line. A point of the disc that lies on no chord is, for each chord, on one side of its line. Two such points lie in the same region exactly when they lie on the same side of every chord. If they are on the same side of each line, the segment between them crosses no chord. If they are on different sides of some line, every path between them in the disc crosses that chord. So each region is the part of the open disc on given sides of all the lines, and as an intersection of a disc with half planes, it is a convex set.

Now draw the chords one at a time. Before the first chord there is one region, the disc. Suppose some chords are drawn, and the new chord crosses $j$ of them inside the disc. The $j$ crossing points are different, since no point lies on three chords, so they cut the new chord into $j + 1$ pieces. Each piece meets no old chord, so it lies in one old region, and it runs across that region from one side to the other. Since the region is convex, the line of the new chord cuts it into two convex parts. Two pieces cannot lie in the same region: the region is convex, so it would contain the part of the new chord between the two pieces, but that part contains a crossing point, which lies on an old chord. So the new chord splits exactly $j + 1$ old regions into two each, and adds $j + 1$ regions. @fig:atk-chord-add shows a step with $j = 3$.

Each crossing point lies on exactly two chords, so it is counted once, at the later of its two chords. Adding up over the chords, the number of regions at the end is
$$ 1 + \sum_{\text{chords}} (j + 1) = 1 + m + c . $$
:::

::: figure fig:atk-chord-add {fig=d11-atk-chord-add}
A new chord, in the accent, crosses three of the four old chords. The three crossing points cut it into four pieces, numbered along the chord. Each piece crosses one old region and cuts it in two, so the regions go from $1 + 4 + 4 = 9$ to $1 + 5 + 7 = 13$.
:::

Now the special case is a count of crossings.

::: proposition prop:atk-circle-regions (Points on a circle)
Put $n$ points on a circle and draw all the chords between them, so that no three chords pass through one point inside the disc. Then the chords cut the disc into
$$ R(n) = 1 + \binom{n}{2} + \binom{n}{4} $$
regions.
:::

::: proof
There are $m = \binom{n}{2}$ chords, one for each pair of points. Two chords that share an end meet only on the circle. Take two chords with four different ends $A, B, C, D$, in this order round the circle. They cross inside the disc exactly when they are the diagonals $AC$ and $BD$ of the convex quadrilateral $ABCD$. The other two ways to pair the four points give the sides $AB, CD$ or $AD, BC$, which do not cross. So each set of 4 of the points gives exactly one crossing, and by the condition on the chords different sets give different crossing points. Hence $c = \binom{n}{4}$, and @lem:atk-chords gives the formula.
:::

The formula gives $1, 2, 4, 8, 16, 31, 57, 99, 163, 256$ for $n = 1, \dots, 10$. The exercises show why the first five values are powers of 2, and extend @lem:atk-chords to the hexagon of @fig:atk-circle-six, where three chords meet at the centre.

The program `CircleRegions` in `examples/D11/smallcases` counts the regions in a third way: it finds the crossing points, builds the plane graph of the drawing and uses Euler's formula, @thm:euler-formula of D1 Chapter 13. On random points it agrees with @prop:atk-circle-regions, and on the corners of a regular hexagon it gives 30.

In both parts of this section the general statement was not a goal in itself. It was a tool, and the special case fell out of it.

::: check chk:atk-generalize
1. Show by induction that $s(n) \le \frac{7}{4} - \frac{1}{n}$ for $n \ge 2$, and deduce $s(n) < \frac{7}{4}$ for all $n \ge 1$.
2. Two chords cross, and a third chord crosses both of them at two different points. How many regions are there? Check with @lem:atk-chords.
3. Compute $R(7)$ and $R(8)$ from @prop:atk-circle-regions.
:::
