---
title: The Method
---

The Method is a letter to Eratosthenes [@heath1912, p. 12]. In it Archimedes tells how he found some results before he proved them [@heath1912, p. 13]:

> certain things first became clear to me by a mechanical method, although they had to be demonstrated by geometry afterwards because their investigation by the said method did not furnish an actual demonstration.

On the same page he says that Eudoxus first proved that a cone is a third of its cylinder, but Democritus first stated it, and deserves a share of the credit. The first theorem that Archimedes found by mechanics is the one of @sec:arch-opening: a segment of a parabola is four thirds of its triangle (p. 14).

## Proposition 1 of the Method

@fig:arch-lever shows the figure of Proposition 1 (pp. 15-18), with the letters of Heath. The segment $ABC$ stands on the chord $AC$. The tangent at $C$ meets the parallel to the axis through $A$ at $F$. The line $CB$ meets $AF$ at $K$, and $H$ is on $CK$ produced, with $KH = CK$. Archimedes takes $CH$ as the bar of a balance with its middle point $K$.

::: figure fig:arch-lever {fig=f12-arch-lever width=0.75}
The lever of Method Proposition 1. The slice $MO$ of the triangle $CFA$ stays where it is. The slice $PO$ of the segment moves to $H$ as $TG$. The two balance about $K$.
:::

A line parallel to the axis meets $AC$ at $O$, the curve at $P$ and $CF$ at $M$. By a property of the parabola, $MO : OP = CA : AO$. So $MO$, where it is, balances a line $TG$ equal to $OP$ with its centre at $H$. Archimedes then says that "the triangle $CFA$ is made up of all the parallel lines like $MO$", and the segment of the lines like $PO$ (p. 17). So the triangle, where it is, balances the segment placed at $H$.

The [[centre-of-mass|centre of gravity]] of the triangle is the point $W$ of $KC$ with $CK = 3KW$. By the law of the lever, the triangle is to the segment as $HK$ is to $KW$, that is, as $3$ to $1$. The triangle $CFA$ is four times the triangle $ABC$, so the segment is four thirds of $ABC$. Then Archimedes writes that "that argument has given a sort of indication that the conclusion is true" (p. 17). For a proof he sends the reader to the proof by geometry of @sec:arch-quadrature.

The **mechanical method** of Archimedes finds an area or a volume in this way. Cut two figures into parallel slices. Balance each slice of the unknown figure against a slice of a known figure on a lever. Then the centre of gravity of the known figure gives the size of the unknown one. Archimedes uses the method to find results, and he proves them by the [[method-of-exhaustion|method of exhaustion]].

## The lever in coordinates

Put the chord on the $x$-axis, with $A = (0, 0)$ and $C = (b, 0)$, and let the parabola be $y = s(x)$ with
$$ s(x) = c\,x(b - x), \qquad c > 0. $$ {#eq:arch-lever-parabola}
The tangent at $C$ has slope $-cb$, so it meets the $y$-axis at $F = (0, cb^2)$. Over the point $x$ the slice $MO$ of the triangle $CFA$ has the length $t(x) = cb(b - x)$, and the slice $OP$ of the segment has the length $s(x)$. The vertex is $B = (b/2, cb^2/4)$, and the line $CB$ meets the $y$-axis at $K = (0, cb^2/2)$, the midpoint of $AF$. Then $H = (-b, cb^2)$. The middle point of $MO$ lies on $CK$, and its horizontal distance from $K$ is $x$. The horizontal distance of $H$ from $K$ is $b$.

::: proposition prop:arch-lever (Method, Proposition 1, in coordinates) {lean="none: the lever is a physical argument, and the modern form is an equality of two integrals that the text proves by the fundamental theorem"}
For every $x$ in $[0, b]$ the slices balance:
$$ b\, s(x) = x\, t(x). $$ {#eq:arch-lever-slices}
So the moments balance, $b \int_0^b s(x)\,dx = \int_0^b x\, t(x)\,dx$. The segment has the area $cb^3/6$, which is a third of the triangle $CFA$ and four thirds of the triangle $ABC$.
:::

::: proof
Both sides of @eq:arch-lever-slices are equal to $cbx(b - x)$. Integrate both sides over $[0, b]$. By the fundamental theorem of calculus (@thm:ftc-second),
$$ \int_0^b x\, t(x)\,dx = cb\Big(\frac{b^3}{2} - \frac{b^3}{3}\Big) = \frac{cb^4}{6}. $$
So $\int_0^b s(x)\,dx = cb^3/6$. The triangle $CFA$ has the base $AF = cb^2$ and the height $b$, so its area is $cb^3/2$. The triangle $ABC$ has the base $b$ and the height $cb^2/4$, so its area is $cb^3/8$. Now $cb^3/6$ is a third of $cb^3/2$ and four thirds of $cb^3/8$.
:::

The moment $cb^4/6$ is the area $cb^3/2$ times $b/3$, and $b/3$ is the horizontal distance of the point $W$ from $K$. A shear $(x, y) \mapsto (x, y + mx)$ keeps areas and vertical lines, and it takes this case to a chord of any slope. So the coordinates lose no generality.

## The sphere

The preface to Sphere and Cylinder I states a result about the sphere. It says that the cylinder with a great circle of the sphere as base and the diameter as height "is itself [*i.e.* in content] half as large again as the sphere, and its surface also [including its bases] is half as large again as the surface of the sphere" [@heath1897, p. 1]. Proposition 34 proves that a sphere is four times the cone with a great circle as base and the radius as height (p. 41). In modern terms these are the formulas of @thm:cone-sphere-volume.

@fig:arch-sphere-cylinder shows the three solids of radius $r$. The cylinder has the volume $2\pi r^3$ and the sphere $\frac43\pi r^3$. The cone with the same base and height has $\frac23\pi r^3$. So sphere, cylinder and cone are as $2 : 3 : 1$. The surfaces are $4\pi r^2$ and $2\pi r \cdot 2r + 2\pi r^2 = 6\pi r^2$.

::: figure fig:arch-sphere-cylinder {fig=f12-arch-sphere-cylinder width=0.35}
A section through the axis: the sphere of radius $r$ in its cylinder, and the cone with the same base and height.
:::

Method Proposition 2 finds the sphere with a lever, as Proposition 1 found the segment (p. 18).

::: example ex:arch-sphere-lever (The sphere on the lever)
Let the sphere have the diameter $AC = 2r$. Put the cone with vertex $A$ and half-angle $45°$, and the cylinder with axis $AC$ and radius $2r$. Put $H$ on $CA$ produced, with $AH = 2r$. At the distance $x$ from $A$ the three slices are discs with the areas $\pi x(2r - x)$, $\pi x^2$ and $4\pi r^2$. The slices of the sphere and the cone, moved to $H$, balance the slice of the cylinder where it is:
$$ 2r\,\big(\pi x(2r - x) + \pi x^2\big) = 4\pi r^2 x. $$
Integrate over $[0, 2r]$. The left side gives $2r(V + \frac83\pi r^3)$, with $V$ the volume of the sphere. The right side gives $8\pi r^4$. So $V = 4\pi r^3 - \frac83\pi r^3 = \frac43\pi r^3$.
:::

## What Netz, Saito and Tchernetska read

In 2001 Netz, Saito and Tchernetska published a new reading of Method Proposition 14 [@netzsaitotchernetska2001]. This proposition finds the volume of a piece of a cylinder cut off by a plane [@heath1912, p. 43]. The new reading rests on a study of the leaves with ultraviolet light and on digital images of one leaf [@netzsaitotchernetska2001, p. 12]. On that leaf Heiberg had found a long gap, and he wrote, in their translation, "I do not guess what was written in such a long lacuna" (p. 12).

In their reading, Archimedes takes three pairs of collections, each infinite in number. The lines in a rectangle are "equal in multitude" to the triangles in a prism, and so on for two more pairs (p. 25). In each pair the objects are matched one with one by the geometry. The authors call this "something rather like a one-to-one correspondence" (p. 25). They say that Archimedes "discusses actual infinities almost as if they possessed numbers" (p. 26).

This reading needs care, for three reasons.

1. The argument stands in the gap that Heiberg could not read. Heath's translation, made from Heiberg's text, puts much of the proposition in square brackets. These brackets mark for the most part Heiberg's restorations [@heath1912, p. 11].
2. The authors write "rather like" and "almost as if". They do not say that Archimedes had a theory of infinite sets.
3. The authors suspect that "there may be no other known places in Greek mathematics" with this use of the phrase (p. 25). So the reading rests on one passage.

So this handbook does not say that Archimedes counted infinite sets. It says that three modern editors read one damaged passage in this way.

## The tomb

Cicero reports that in his quaestorship he found the tomb of Archimedes, overgrown with shrubs and briers, when the people of Syracuse knew nothing of it [@yonge1888, p. 186]. He remembered verses which said that a sphere with a cylinder stood on the tomb. He knew it by "a small column standing out a little above the briers, with the figure of a sphere and a cylinder upon it" (p. 187). The MacTutor biography puts Cicero's stay in Sicily in 75 BC [@oconnor1999ar]. That is 137 years after the death of Archimedes in 212 BC. We did not confirm the year in a primary source. The story is Cicero's report, and this handbook tells it as that.

## What the restatement loses

The restatement replaces "made up of all the parallel lines" by an integral. A line has no width, and no sum of lines is an area. Archimedes says only that the argument is not a proof; he does not say why. The [[riemann-integral|Riemann integral]] adds strips of small width and takes a limit. So the restatement proves what Archimedes said that his argument did not prove.

It also hides the physics. In the restatement the balance of slices is the identity @eq:arch-lever-slices, and the centre of gravity is a quotient of two integrals. For Archimedes the centre of gravity of the triangle was a result of his Equilibrium of Planes, which the Method cites (p. 17). The lever was the way that he found the number $\frac43$.

::: check chk:arch-method

1. In @prop:arch-lever, check @eq:arch-lever-slices at $x = b/2$ with $b = 2$ and $c = 1$.
2. Why does the restatement need no centre of gravity, and what does it use in its place?
3. In @ex:arch-sphere-lever, check the balance of the slices at $x = r$.
4. Which phrases in the paper of Netz, Saito and Tchernetska show that they do not claim a theory of infinite sets?
:::
