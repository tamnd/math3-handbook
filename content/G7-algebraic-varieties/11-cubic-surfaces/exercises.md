---
title: Exercises
---

As always in this book, $k$ is an algebraically closed field of any characteristic, unless the exercise says otherwise.

::: exercise exr:cubs-triple-plane {level=1}
Find all singular points of the surface $xyz = w^3$ for $\operatorname{char} k \ne 3$. Which planes $z = cw$ and $z = cx$ cut the surface in a cubic with a multiple factor? Compare with @prop:cubs-plane-sections.
:::

::: exercise exr:cubs-clebsch-line {level=1}
Which three lines of the Clebsch diagonal surface pass through the point $[1 : -1 : 0 : 0 : 0]$? Why are there no more lines through it?
:::

::: exercise exr:cubs-ten {level=1}
List in Schläfli's notation the ten lines that meet $a_1$, and sort them into the five tritangent planes through $a_1$. Do the same for $c_{12}$.
:::

::: exercise exr:cubs-fermat-tritangent {level=2}
Let $\operatorname{char} k \ne 2, 3$. List the $45$ tritangent planes of the Fermat surface. In which of them do the three lines pass through one point?
:::

::: exercise exr:cubs-triple-cover {level=2}
Let $\operatorname{char} k \ne 3$, and let $f(x, y, z)$ be a smooth form of degree $3$.

1. Show that $w^3 = f(x, y, z)$ is a smooth cubic surface.
2. A tangent line $t$ of the curve $f = 0$ at a point $p$ is a *flex tangent* if $f$ on $t$ has a zero of order $3$ at $p$. Show that the plane through $t$ and $[0 : 0 : 0 : 1]$ cuts the surface in three lines through one point.
3. The curve $f = 0$ has exactly nine flex tangents. Show that this follows from @thm:cubs-27.
:::

::: exercise exr:cubs-third-line {level=2}
Let $l$ and $m$ be two lines of a smooth cubic surface $S$ that meet. Show that there is exactly one line $n$ of $S$ such that $l, m, n$ are the lines of a tritangent plane. Find $n$ for the pairs $a_1, b_2$ and $a_1, c_{12}$ and $c_{14}, c_{26}$. Show that a line of $S$ that meets neither $l$ nor $m$ meets $n$.
:::

::: exercise exr:cubs-skew-pairs {level=2}
Count the $216$ skew pairs of lines again by their kinds in Schläfli's notation. For how many skew pairs is $c_{12}$ one of the five transversals?
:::

::: exercise exr:cubs-forty-five {level=2}
1. List the $45$ tritangent planes in Schläfli's notation, sorted into two kinds.
2. Let $H$ and $H'$ be two tritangent planes without a common line of $S$. Show that each line of $S$ in $H$ meets exactly one line of $S$ in $H'$.
:::

::: exercise exr:cubs-cayley-lines {level=2}
Show that the surface of Cayley @eq:cubs-cayley contains exactly nine lines. Write its equation as $xy(z + w) = -zw(x + y)$ and look at the factors on a line.
:::

::: exercise exr:cubs-three-lines {level=3}
Prove part 3 of @prop:cubs-three-lines. That is, a point $p$ of a smooth cubic surface $S$ lies on exactly three lines of $S$ if and only if it has multiplicity $3$ on the section by its tangent plane.
:::

::: exercise exr:cubs-multiple-root {level=3}
Let $F$ be a form of degree $3$ that is $0$ on the line $l$. Let $p \notin l$ be a singular point of $F$, that is, a point where $F$ and its derivatives are $0$.

1. Show that $\Delta = 0$, or that the plane through $l$ and $p$ is a multiple zero of $\Delta$.
2. Compute $\Delta$ for Cayley's surface and the line $x + y = z + w = 0$.
3. Show that $\Delta = 0$ occurs, for a cone over a cubic curve.
:::

::: exercise exr:cubs-seventy-two {level=3}
Find all sixes in Schläfli's notation, and sort them by the number of the lines $a_i$. Then list the $36$ double-sixes.
:::

::: exercise exr:cubs-four-parameters {level=3}
1. Let $S$ be a smooth cubic surface. Show that only finitely many projective maps of $\mathbb{P}^3$ send $S$ to itself.
2. The cubic surfaces are the points of a $\mathbb{P}^{19}$, and the smooth ones are an open subset $U$. Show that the surfaces that come from a given $S$ by projective maps form a set whose closure has dimension $15$. In this sense smooth cubic surfaces depend on $19 - 15 = 4$ parameters.
3. Find the number $4$ again from six points of the plane.
:::

::: exercise exr:cubs-fermat-group {level=3}
Let $\operatorname{char} k \ne 3$. Show that the permutations of the coordinates and the multiplications of coordinates by cube roots of $1$ give a group of $648$ projective maps that send the Fermat surface to itself. Show that it joins all $27$ lines. How many elements of it fix a given line?
:::

::: exercise exr:cubs-real-lines {level=4 source=segre1942}
Let $S$ be a smooth cubic surface with real coefficients. The complex conjugation gives a symmetry $\tau$ of the configuration with $\tau^2 = 1$.

1. Show that $S$ has a real line $l$.
2. The conjugation permutes the five tritangent planes through $l$. Let $t$ be the number of the pairs of planes that it exchanges. Let $n$ be the number of the real planes whose two other lines are exchanged. Express the number of the real lines that meet $l$ by $t$ and $n$.
3. Each of the $16$ lines that do not meet $l$ meets exactly one of the two other lines in each of the five planes. Show that two of these choices of five lines always differ in an even number of planes, and that all $16$ choices that differ from one of them in an even number of planes occur.
4. Conclude that $S$ has $27$, $15$, $7$ or $3$ real lines.
:::

::: exercise exr:cubs-monodromy {level=4 source=harris1979}
Consider the set $M$ of all pairs of a smooth cubic surface $S$ and an ordered six $(l_1, \dots, l_6)$ of its lines.

1. Show that each ordered six consists of the lines $a_1, \dots, a_6$ for a suitable map $S \to \mathbb{P}^2$ as in @thm:cubs-six-points.
2. Let $V$ be the open set of the six-tuples of points in general position for cubics in $(\mathbb{P}^2)^6$. Show that $V$ is covered by open sets $V'$ on which the cubics through the six points have a basis that is given by polynomials. Conclude that $M$ is a union of images of the irreducible varieties $V' \times \mathrm{GL}_4(k)$.
3. A closed path in the space of the smooth complex cubic surfaces moves the $27$ lines and gives a symmetry. Use the fact that an irreducible complex variety is connected, also without a proper closed subset. Conclude that all $51840$ symmetries come from such paths.
:::

::: exercise exr:cubs-random {level=2 compute=true}
Choose $1000$ random forms of degree $3$ over $\mathbb{F}_7$ that are smooth over the algebraic closure. Count the lines over $\mathbb{F}_7$ on each surface. Which numbers occur, and what is their mean value? To test for smoothness, show first that $F$ is smooth if the products of its four derivatives with all monomials of degree $3$ span the space of the forms of degree $5$.
:::

::: exercise exr:cubs-lean {level=1 lean=true}
The points $[-\zeta y : y : -\eta w : w]$ with $\zeta^3 = \eta^3 = 1$ form one of the lines @eq:cubs-fermat-lines. Prove in Lean that they lie on the Fermat surface.

```lean
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Field.Basic

example {K : Type*} [Field K] (ζ η y w : K) (h : ζ ^ 3 = 1) (h' : η ^ 3 = 1) :
    (-(ζ * y)) ^ 3 + y ^ 3 + (-(η * w)) ^ 3 + w ^ 3 = 0 := by
  sorry
```
:::

## Talk about it

- Explain to a friend why a plane triangle of lines is enough to find the number $27$.
- Discuss with your group: why does the theorem need smooth surfaces, an algebraically closed field and projective space? Give an example for each.
- Teach the main idea in your own words: how do six points of the plane give a surface in space with $27$ lines?
- Project: build a model of the Clebsch diagonal surface with its $27$ lines, on paper, on a screen or with a 3D printer. Mark the ten Eckardt points.
