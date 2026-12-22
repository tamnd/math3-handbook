---
title: Lines on surfaces
---

## Counting conditions

A plane in $\mathbb{P}^3$ contains a $\mathbb{P}^2$ of lines. The quadric $x_0x_3 = x_1x_2$ contains two families of lines, each with one parameter (@ex:mrat-quadric). What happens for surfaces of a higher degree?

Let $F \ne 0$ be a form of degree $d \ge 1$ in $x_0, x_1, x_2, x_3$, and let $X = V(F) \subset \mathbb{P}^3$. A line $L$ lies in $X$ if and only if the restriction of $F$ to $L$ is $0$. This restriction is a form of degree $d$ in two variables, with $d + 1$ coefficients. So we have $d + 1$ conditions on the four parameters of $L$. We expect a family of dimension $3 - d$: a surface of degree $3$ should have finitely many lines, and one of degree $4$ should have none.

Again this is a guess. The **variety of lines on a surface** $X = V(F)$ is the set $\mathcal{L}(X)$ of the lines $L \in \mathrm{Gr}(2, 4)$ with $L \subset X$. It is a fibre of a projection of the incidence variety
$$ J = \{ (L, [F]) \in \mathrm{Gr}(2, 4) \times \mathbb{P}(S_d) : F = 0 \text{ on } L \} \ \to \ \mathbb{P}(S_d) $$ {#eq:grsm-lines-incidence}
of @prop:grsm-incidence, so it is a closed subset of $\mathrm{Gr}(2, 4)$. Here $S = k[x_0, x_1, x_2, x_3]$. To say something about it, we need at least one surface that we know completely.

::: example ex:grsm-three-lines (A cubic surface with three lines)
Write $x, y, z, w$ for the coordinates of $\mathbb{P}^3$, and let $X$ be the surface $xyz = w^3$. In the plane $w = 0$ the equation becomes $xyz = 0$. So $X$ contains the three lines $x = w = 0$, $y = w = 0$ and $z = w = 0$ (@fig:grsm-three-lines). There are no others.

To see this, let $L \subset X$ be a line that does not lie in the plane $w = 0$. On $L$ the four coordinates are linear forms $x, y, z, w \in k[s, t]$, and $w \ne 0$. We have $xyz = w^3$ in $k[s, t]$. The linear form $w$ is irreducible, and $k[s, t]$ has unique factorization. So $x$, $y$ and $z$ are constant multiples of $w$. But then all four coordinates are $0$ at the zero of $w$, and this is impossible for a point of $\mathbb{P}^3$. The proof works in every characteristic.
:::

::: figure fig:grsm-three-lines {fig=g7-grsm-three-lines width=0.62}
The three lines of the surface $xyz = w^3$ are the sides of a triangle in the plane $w = 0$. A line outside this plane does not lie in the surface.
:::

## Every cubic surface contains a line

One surface with finitely many lines is enough to decide the question for all surfaces of degree $3$.

::: theorem thm:grsm-lines-surfaces (Lines on surfaces)
Let $S_d$ be the space of the forms of degree $d$ in four variables over $k$.

1. For every form $F \ne 0$ of degree $3$ the surface $V(F) \subset \mathbb{P}^3$ contains a line.
2. There is a nonempty open subset of $\mathbb{P}(S_3)$ such that for each $[F]$ in it the surface $V(F)$ contains only finitely many lines.
3. For $d \ge 4$ there is a nonempty open subset of $\mathbb{P}(S_d)$ such that for each $[F]$ in it the surface $V(F)$ contains no line.
:::

::: proof
Let $N = \dim \mathbb{P}(S_d)$. By @prop:grsm-incidence with $r = 2$ and $n = 4$, the variety $J$ in @eq:grsm-lines-incidence is projective and irreducible, and
$$ \dim J = 4 + N - (d + 1) = N + 3 - d . $$
Let $\pi : J \to \mathbb{P}(S_d)$ be the projection. Its image $\pi(J)$ is the set of the $[F]$ for which $V(F)$ contains a line. It is closed (@cor:mrat-image). It is irreducible, because $J$ is, and $\dim \pi(J) \le \dim J$ (@thm:vdim-fibres).

*Degree at least 4.* Now $\dim \pi(J) \le N + 3 - d < N$. So $\pi(J) \ne \mathbb{P}(S_d)$, and the complement of $\pi(J)$ is the open set of part 3.

*Degree 3.* Now $\dim J = N$. The fibre of $\pi$ over the point $[xyz - w^3]$ has exactly three points by @ex:grsm-three-lines, so its dimension is $0$. By part 1 of @thm:vdim-fibres, applied to $J \to \pi(J)$, each component of this fibre has dimension at least $\dim J - \dim \pi(J)$. Hence $\dim \pi(J) \ge \dim J = N$. A closed subset of dimension $N$ of the irreducible variety $\mathbb{P}(S_3)$ is the whole space. So $\pi$ is surjective, and this is part 1. By part 2 of @thm:vdim-fibres there is a nonempty open set over which the fibres have pure dimension $N - N = 0$. These fibres are finite sets.
:::

Look at what the proof used. To find a line on *every* cubic surface, we did not solve any equations. We needed one surface with a finite positive number of lines. A surface with no lines or with infinitely many lines, such as $w^3 = 0$ or a cone, would not have helped.

The form $F$ may have multiple factors or several factors. For $F = w^3$ the statement of part 1 is easy, for a smooth cubic surface it is not. The number of the lines on a smooth cubic surface is always the same. Chapter 11 proves this and finds the number, and its proof starts from one line, by part 1.

::: pitfall pit:grsm-special (General does not mean every)
Part 3 is about the points of an open set, and not about all surfaces of degree $d \ge 4$. The surface $x^d + w^d = y^d + z^d$ contains the line $x = y$, $w = z$ for every $d$. A plane together with any surface of degree $d - 1$ is a surface of degree $d$ with infinitely many lines. The set $\pi(J)$ of all surfaces with a line has dimension at most $N + 3 - d$. So the forms whose surface contains a line satisfy at least $d - 3$ conditions.
:::

A real picture shows less than the theorem says. The theorem is about lines over an algebraically closed field. A cubic surface with real coefficients contains a line over $\mathbb{C}$, and we do not see this line if its equations are not real. Over a finite field the same can happen: @exr:grsm-f2-cubic asks for a smooth cubic surface over $\mathbb{F}_2$ that contains no line with equations over $\mathbb{F}_2$.

## Other degrees and dimensions

For $d = 1$ the variety of lines is the plane $\Pi_h$ in the Klein quadric. For $d = 2$ every surface contains a line (@exr:grsm-quadric-line). So $\pi$ is surjective, and by @thm:vdim-fibres each component of $\mathcal{L}(X)$ has dimension at least $(N + 1) - N = 1$. So a quadric surface always contains infinitely many lines. For a smooth quadric surface they form two conics in the Klein quadric (@exr:grsm-quadric-conics).

::: example ex:grsm-expected (Lines on hypersurfaces)
In $\mathbb{P}^{n - 1}$ the lines have $2(n - 2)$ parameters, and a hypersurface of degree $d$ gives $d + 1$ conditions. So the expected dimension of the family of its lines is
$$ 2(n - 2) - (d + 1) . $$ {#eq:grsm-expected}
If this number is negative, the proof of part 3 shows that a general hypersurface of degree $d$ contains no line. The number is $0$ for cubic surfaces in $\mathbb{P}^3$, for hypersurfaces of degree $5$ in $\mathbb{P}^4$, and in general for the degree $2n - 5$ in $\mathbb{P}^{n - 1}$. In these cases one can ask for the number of lines. For degree $5$ in $\mathbb{P}^4$ the answer is $2875$ (@exr:grsm-quintic).
:::

::: check chk:grsm-lines
1. Where does the proof of part 1 fail for $d = 4$?
2. The surface $xyz = w^3$ has finitely many lines. Does this show that a surface $V(F)$ near it, with $F$ in some nonempty open set that contains $xyz - w^3$, has finitely many lines? Use @cor:vdim-semicontinuous.
3. What is the expected dimension of the family of the lines on a hypersurface of degree $3$ in $\mathbb{P}^4$?
:::
