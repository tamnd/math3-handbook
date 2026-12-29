---
title: Dido's question
---

## A rope around a field

In Book 1 of the Aeneid, Virgil tells how the people of Dido came to the coast of Africa. They bought ground there, "taurino quantum possent circumdare tergo", as much as they could surround with the hide of a bull, and they called the place Byrsa from this deal (lines 365 to 368 of [@vergil2026]). The text does not say how they used the hide. The question that mathematicians took from the story is this: a rope has the length $L$, and its ends are tied together. Which closed curve made by the rope surrounds the largest area?

Three answers that come to mind are a square, a regular hexagon and a circle. The square has the side $L/4$ and the area $L^2/16$. The regular hexagon has the side $L/6$, and it consists of six equilateral triangles of area $\frac{\sqrt{3}}{4} (L/6)^2$, so its area is $L^2/(8\sqrt{3})$. The circle has the radius $L/(2\pi)$ and the area $L^2/(4\pi)$. For $L = 1$ these areas are

$$ 0.0625 , \qquad 0.0722 , \qquad 0.0796 . $$

So the hexagon is better than the square, and the circle is better than both, as in @fig:isym-dido. The quotient $L^2/(4\pi A)$ of a curve of length $L$ around the area $A$ is $1$ for the circle. For the regular $m$-gon with the circumradius $1$, the side is $2 \sin(\pi/m)$ and the area is $\frac{m}{2} \sin(2\pi/m)$, so

$$ \frac{L^2}{4\pi A} = \frac{4 m^2 \sin^2(\pi/m)}{2\pi m \sin(2\pi/m)} = \frac{m \tan(\pi/m)}{\pi} . $$

This is $1.6540$ for $m = 3$, $1.2732$ for $m = 4$ and $1.1027$ for $m = 6$, and it tends to $1$ as $m \to \infty$. This quotient is the inverse of the isoperimetric ratio of @prop:gpc-polygons.

::: figure fig:isym-dido {fig=g26-isym-dido width=0.9}
Four closed curves of length $1$: a rectangle with the sides $0.4$ and $0.1$, a square, a regular hexagon and a circle. The numbers are the areas inside, $0.0400$, $0.0625$, $0.0722$ and $0.0796$.
:::

The isoperimetric inequality says that no curve of length $L$ surrounds more than $L^2/(4\pi)$. The volume G3 proves it for closed curves that are smooth on finitely many pieces (@thm:gpc-isoperimetric). In this chapter we prove it for convex bodies in every dimension, and we prove that only the balls give equality.

## Solids

In space the question is about a surface around a volume. A ball of radius $r$ has the surface area $S = 4\pi r^2$ and the volume $V = \frac{4\pi}{3} r^3$, so $S^3 = 64 \pi^3 r^6 = 36\pi V^2$. For other solids we compare $S^3$ with $36 \pi V^2$. The table gives the five regular solids with the edge $1$. The program `examples/G26/isoperimetric` computes the last column.

| Solid | Faces | $S$ | $V$ | $S^3/(36\pi V^2)$ |
| --- | --- | --- | --- | --- |
| tetrahedron | 4 triangles | $\sqrt{3}$ | $\sqrt{2}/12$ | $3.3080$ |
| cube | 6 squares | $6$ | $1$ | $1.9099$ |
| octahedron | 8 triangles | $2\sqrt{3}$ | $\sqrt{2}/3$ | $1.6540$ |
| dodecahedron | 12 pentagons | $3\sqrt{25 + 10\sqrt{5}}$ | $(15 + 7\sqrt{5})/4$ | $1.3250$ |
| icosahedron | 20 triangles | $5\sqrt{3}$ | $5(3 + \sqrt{5})/12$ | $1.2066$ |

The quotient falls as the number of faces grows, and the ball has the quotient $1$, as in @fig:isym-solids. Each regular solid has an inscribed ball of some radius $r$ that touches all faces. The pyramids over the faces with the apex at the centre have the height $r$, so $V = Sr/3$. Then

$$ \frac{S^3}{36\pi V^2} = \frac{27 V^3}{36 \pi r^3 V^2} = \frac{V}{\frac{4\pi}{3} r^3} , $$

the volume of the solid divided by the volume of the ball inside it. @sec:isym-lindelof shows that this is no accident: a polytope that is circumscribed about a ball has the least surface among the polytopes with the same directions of facets.

::: figure fig:isym-solids {fig=g26-isym-solids width=0.95}
The five regular solids and the ball, each with its quotient $S^3/(36\pi V^2)$: $3.3080$, $1.9099$, $1.6540$, $1.3250$, $1.2066$ and $1$.
:::

## The plan of the chapter

For a convex body $K \subseteq \mathbb{R}^n$ the inequality reads $S(K)^n \ge n^n \kappa_n \operatorname{vol}(K)^{n-1}$, where $\kappa_n = \operatorname{vol}(B)$. For $n = 2$ the surface area $S(K)$ is the perimeter $L$ and $\kappa_2 = \pi$, so this is $L^2 \ge 4\pi A$. For $n = 3$ it is $S^3 \ge 27 \cdot \frac{4\pi}{3} V^2 = 36\pi V^2$.

@sec:isym-surface shows that the surface area $S(K)$ of Chapter 6 measures the boundary of $K$. @sec:isym-theorem proves the inequality and finds the case of equality. @sec:isym-steiner brings each body near a ball by Steiner symmetrization and gives a second proof. @sec:isym-width compares the volume with the diameter and with the mean width. @sec:isym-bonnesen proves Bonnesen's inequality, which bounds the distance from a plane body to a disc by $L^2 - 4\pi A$. @sec:isym-lindelof answers Dido's question for polytopes with given directions of facets, and @sec:isym-stability states a sharp form for bodies near the ball.

::: check chk:isym-opening

1. A rope of length $1$ surrounds a rectangle with the sides $a$ and $\frac12 - a$. Which $a$ gives the largest area, and what is that area?
2. Find $S^3/(36\pi V^2)$ for the cube from the formula $V/(\frac{4\pi}{3} r^3)$ with the inscribed ball.
3. Find $L^2/(4\pi A)$ for the equilateral triangle directly from its side and height.
:::
