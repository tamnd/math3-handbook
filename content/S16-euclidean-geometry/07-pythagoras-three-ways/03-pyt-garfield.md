---
title: Garfield's trapezoid
---

In 1876 James A. Garfield, then a member of the United States Congress, found a short proof of the theorem of Pythagoras and published it in the *New England Journal of Education* [@loomis1940]. Five years later he became president of the United States. His proof puts two copies of the right triangle side by side and adds one more triangle. The three triangles make a trapezoid, and the proof computes its area in two ways.

The proof uses the facts about area of @sec:pyt-euclid and one more from S7, Chapter 7: a trapezoid with the parallel sides $x$ and $y$ and the height $h$ has the area $\tfrac12 (x + y) h$. Chapter 10 proves this formula too.

::: theorem thm:pyt-garfield (Garfield's proof)
Let $a$ and $b$ be the legs and $c$ the hypotenuse of a right triangle. Build the trapezoid of @fig:pyt-garfield (a) from two copies of the triangle and a right isosceles triangle with the legs $c$. Its area is both $\tfrac12 (a + b)^2$ and $ab + \tfrac12 c^2$. So $a^2 + b^2 = c^2$.
:::

::: figure fig:pyt-garfield {fig=s16-pyt-garfield width=0.95}
(a) Garfield's trapezoid $PQVU$. The triangles $UPZ$ and $ZQV$ are copies of the right triangle with the legs $a$ and $b$, and the triangle $UZV$ has a right angle at $Z$. (b) Four copies of the triangle in a square with the side $a + b$. The trapezoid of (a) is half of this square.
:::

::: proof
On a line choose points $P$, $Z$ and $Q$ in this order with $PZ = b$ and $ZQ = a$, so $PQ = a + b$. On one side of the line, erect perpendiculars at $P$ and at $Q$, and on them choose the points $U$ and $V$ with $PU = a$ and $QV = b$ (Axioms 2 and 4).

The triangle $UPZ$ has the legs $PU = a$ and $PZ = b$ with a right angle between them. By SAS (@def:cgr-axiom-sas) it is congruent to our right triangle, so $UZ = c$. In the same way the triangle $ZQV$, with the legs $ZQ = a$ and $QV = b$, has $ZV = c$. Under the matching $P \to Q$, $U \to Z$, $Z \to V$ these two triangles are congruent, so $\angle QZV = \angle PUZ$.

The angles at $Z$ on one side of the line $PQ$ add up to a straight angle:
$$ \angle PZU + \angle UZV + \angle VZQ = 180^\circ . $$
In the right triangle $UPZ$, $\angle PZU + \angle PUZ = 90^\circ$ (@cor:pll-angle-facts). We replace $\angle PUZ$ by the equal angle $\angle VZQ$ and get $\angle PZU + \angle VZQ = 90^\circ$, so $\angle UZV = 90^\circ$.

The lines $PU$ and $QV$ are both perpendicular to $PQ$, so they are parallel, and $PQVU$ is a trapezoid with the parallel sides $PU = a$ and $QV = b$ and the height $PQ = a + b$. Its area is
$$ \tfrac12 (a + b)(a + b) = \tfrac12 (a^2 + 2ab + b^2) . $$
The segments $ZU$ and $ZV$ cut the trapezoid into three triangles. Two have the area $\tfrac12 ab$, and the third has the legs $c$ and $c$ with a right angle between them, so its area is $\tfrac12 c^2$. The sum is $ab + \tfrac12 c^2$. The two expressions for the area are equal:
$$ \tfrac12 a^2 + ab + \tfrac12 b^2 = ab + \tfrac12 c^2 . $$
Subtract $ab$ and multiply by 2: $a^2 + b^2 = c^2$.
:::

In the proof, the angle at $Z$ needs the angle sum, so this proof uses the parallel axiom too, as @rem:pyt-parallel says every proof must. The area formula for the trapezoid needs it as well, through the properties of a parallelogram.

## Four triangles in a square

Garfield's figure is half of an older one. Put four copies of the right triangle in a square with the side $a + b$, as in @fig:pyt-garfield (b). Each side of the big square is cut into the pieces $a$ and $b$. The argument of the proof above, at each corner of the inner shape, shows that the inner shape has four right angles. Its four sides are hypotenuses, so it is a square with the side $c$. Now count the area in two ways:
$$ (a + b)^2 = 4 \cdot \tfrac12 ab + c^2, \quad\text{so}\quad a^2 + 2ab + b^2 = 2ab + c^2 . $$
This is the same equation as Garfield's, multiplied by 2. Cut the square of (b) along a diagonal of the inner square, and you get two copies of Garfield's trapezoid.

::: example ex:pyt-rearrange (Moving the four triangles)
Many books show the same idea without algebra. In the square with the side $a + b$, first place the four triangles as in @fig:pyt-garfield (b): the part not covered is the square $c^2$. Then slide the triangles into two rectangles $a \times b$ in two corners of the big square: the part not covered is now a square $a^2$ and a square $b^2$. The four triangles cover the same area in both positions, so the uncovered parts have equal areas: $c^2 = a^2 + b^2$. @exr:pyt-rearrange asks you to draw the second position.
:::

::: pitfall pit:pyt-picture-proof (A picture is not yet a proof)
A figure such as @fig:pyt-garfield (b) suggests that the inner shape is a square. To prove it, we must show its four angles are right angles. In the proof of @thm:pyt-garfield this was the step with $\angle UZV$, and it used the angle sum. A proof that only shows the picture has skipped the only step that needs the geometry of the plane.
:::

::: check chk:pyt-garfield
1. Find the area of Garfield's trapezoid for the triangle with the legs 3 and 4, in two ways.
2. In the proof of @thm:pyt-garfield, why is $PQVU$ a trapezoid?
3. Which fact about area does the proof use that Euclid's proof does not?
:::
