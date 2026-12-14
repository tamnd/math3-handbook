---
title: Notes
---

## History

That an equation of the first degree in $x$ and $y$ describes a straight line was one of the first results of coordinate geometry. Pierre de Fermat proved it in a short work written around 1636, and René Descartes published his *Géométrie* in 1637 [@stillwell2010, Chapter 7]. Both books named points by numbers, but neither used vectors. A line was the set of the points whose numbers satisfy an equation, as in @prop:line-normal-equation.

The vector form $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ came two centuries later, with the calculus of vectors. Hermann Grassmann computed with points and directed segments in his book of 1844 [@crowe1967]. Josiah Willard Gibbs wrote the dot product with a dot, as we do. He printed his *Elements of Vector Analysis* privately in 1881 and 1884, for his students at Yale [@crowe1967]. From there the notation of this chapter passed into the textbooks of physics and engineering.

## Where it goes

In Chapter 5 the vector equation of a line works in space without change: the vectors get a third component. The equation $n_1 x + n_2 y = c$ does not stay a line in space. With a third term, $n_1 x + n_2 y + n_3 z = c$ describes a plane, and the proof of @thm:distance-point-line gives the distance from a point to a plane.

In physics, $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ is a motion at constant velocity $\mathbf{d}$, as for the ship. In calculus, the position $\mathbf{r}(t)$ can depend on $t$ in other ways, and the point then moves on a curve. Computer graphics sends rays of light from the eye along lines $\mathbf{a} + t\mathbf{d}$ with $t \ge 0$, and finds where each ray first meets an object. In A1 Linear Algebra, lines and planes through the origin become the first examples of subspaces, and the foot of the perpendicular becomes the projection on a subspace.

## Other books

Gelfand, Glagoleva and Kirillov [@gelfand1990] teach coordinates in the plane and in space to school students, with many problems. Strang and Herman [@strang2016, Section 2.5] treat lines and planes in vector form, in space as well as in the plane. Rusczyk [@rusczyk2009] has problems on lines and vectors at the level of mathematics competitions. Coxeter and Greitzer [@coxeter1967] prove facts about the lines of a triangle without coordinates; @exr:bisectors-meet proves one of them with vectors.
