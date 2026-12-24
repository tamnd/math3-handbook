---
title: A sphere turned inside out
---

Can a closed curve in the plane be turned inside out, so that its left side becomes its right side? Can a sphere in space? This section says what the questions mean and why the first attempts fail.

## The rules of the game

A curve $c \colon \mathbb{R} \to \mathbb{R}^2$ with period $1$ is *regular* if $c'(s) \neq 0$ for all $s$. We move it through regular curves $c_t$ that depend smoothly on $s$ and $t$. The curve may cross itself, but the derivative with respect to $s$ is never $0$. This rule excludes a corner, and it also excludes a loop that shrinks to a point.

For a surface the rule is the same in one more dimension. We move the sphere $S^2 \subset \mathbb{R}^3$ through smooth maps $f_t \colon S^2 \to \mathbb{R}^3$. Two sheets may pass through each other, but each differential $d(f_t)_x$ is injective. In other words, each $f_t$ is an [[immersion|immersion]]. A point $x$ where $d(f_t)_x$ is not injective is a *crease* of $f_t$. At a crease the surface has no tangent plane that comes from the map.

Let us paint the outer side of $S^2$ red. How does the paint move? Let $(u, v)$ be a positive basis of $T_xS^2$, which means $\det(x, u, v) > 0$. For an immersion $f$ the vector
$$ \nu_f(x) = \frac{df_x(u) \times df_x(v)}{|df_x(u) \times df_x(v)|} $$ {#eq:hpri-normal}
does not depend on the choice of the positive basis. It is a unit normal vector of the surface at $f(x)$, and it depends continuously on $f$ and its first derivatives. For the inclusion it is $\nu(x) = x$. So $\nu_f$ points to the red side during the whole motion.

For the map $f(x) = -x$ we have $\nu_f(x) = (-u) \times (-v) / |u \times v| = x$. This vector stands at the point $-x$, and there it points to the centre of the sphere. So the red side is now inside. *To turn the sphere inside out* means to go from $x \mapsto x$ to $x \mapsto -x$ through immersions.

## Two attempts

::: example ex:hpri-flat (Push the halves through each other)
Take the unit circle and squeeze the vertical direction:
$$ c_t(s) = \bigl( \cos 2\pi s, \ (1 - 2t) \sin 2\pi s \bigr), \qquad 0 \leq t \leq 1 . $$
The curve $c_1$ is the circle with the opposite direction. But $c_{1/2}$ runs back and forth on a segment, and $c_{1/2}'(s) = 0$ for $s = 0$ and $s = 1/2$. Panel (a) of @fig:hpri-opening shows a regular variant. The two parts pass through each other, but two loops remain, and they must shrink to points.

The map $f_t(x, y, z) = (x, y, (1 - 2t) z)$ does the same with the sphere. It ends with the reflection $(x, y, -z)$, which also has the red side inside. At $t = 1/2$ the sphere is folded flat onto a disc. At a point of the equator the vertical vector $(0, 0, 1)$ is tangent to the sphere and goes to $\mathbf{0}$. So the whole equator is a crease. Panel (b) shows the regular variant for the sphere: the halves have passed through each other, and a narrow loop runs around the equator.

The map $f_t(x) = (1 - 2t) x$ is worse. It ends with $-x$, but at $t = 1/2$ the whole sphere is one point.
:::

For the circle no other attempt is better. The tangent of a regular closed curve turns by a whole number of full turns, and this number cannot jump during the motion. It is $1$ for the circle and $-1$ for the circle with the opposite direction. @sec:hpri-regular proves this, and it also proves that this number is the only obstruction.

For the sphere a similar number exists, but it does not change under $x \mapsto -x$. In 1959 Smale proved that all immersions of $S^2$ in $\mathbb{R}^3$ can be moved into each other [@smale1959]. So the sphere *can* be turned inside out. The proof gave no picture, and it took years until people could draw the stages.

## The idea of this chapter

Look again at $f_t(x) = (1 - 2t) x$. The map itself is bad at $t = 1/2$. But suppose that we carry with each $x$ also a plane, and an injective linear map $A_t(x) \colon T_xS^2 \to \mathbb{R}^3$ onto this plane. At the start $A_0(x)$ is the inclusion and at the end it is $-1$. Between them we can rotate $T_xS^2$ by the angle $\pi t$ around the axis $x$. This is injective at all times. So there is no obstruction if the map and the planes may move independently. We call such a pair a formal immersion.

Then we have to make the planes tangent to the surface. This is done by *corrugation*: fast small waves are added to the surface, and their slopes are chosen so that the surface follows the given planes on average. The main result @thm:hpri-ample says that this always works if the set of allowed derivatives has a certain convexity property. It holds for immersions as soon as the target has a larger dimension than the source.

For closed curves in the plane the dimension of the target is also larger. So the theorem holds for them too, and the turning number says exactly which formal immersions can be moved into each other.

::: pitfall pit:hpri-smooth-crease (A smooth family can have a crease)
In @ex:hpri-flat each $f_t$ is a smooth map, and the family is smooth in $t$. Smoothness of the maps does not exclude a crease. The condition is on the rank of the differential, for each $x$ and each $t$.
:::

::: check chk:hpri-opening
1. Show that the vector of @eq:hpri-normal for the reflection $f(x, y, z) = (x, y, -z)$ at the north pole points into the sphere.
2. The curve $c_t(s) = (\cos 2\pi s, \sin 2\pi s) + t (\cos 4\pi s, \sin 4\pi s)$ is given for $0 \leq t \leq 1$. For which $t$ is it not regular?
3. Why is the rule "each $f_t$ is injective" too strong for the question of this chapter? What does the outer side of an embedded sphere do during a motion through embeddings?
:::
