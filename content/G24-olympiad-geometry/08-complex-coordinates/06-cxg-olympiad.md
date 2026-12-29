---
title: Two olympiad problems
---

In the first problem, complex numbers turn twelve points into one computation. In the second, they give no gain, and we say why.

## Twelve points of a square

::: example ex:cxg-imo1977 (IMO 1977, Problem 1)
The equilateral triangles $ABK$, $BCL$, $CDM$ and $DAN$ are inside the square $ABCD$. Take the midpoints of the four segments $KL$, $LM$, $MN$, $NK$ and of the eight segments $AK$, $BK$, $BL$, $CL$, $CM$, $DM$, $DN$, $AN$. Prove that they are the twelve vertices of a regular polygon.

*The search.* The figure does not change when we turn it through $90^\circ$ about the centre. A turn through $90^\circ$ is the product with $i$. So if we find three of the midpoints, the turns give the other nine.

::: proof
A translation, a turn, a homothety and a reflection do not change the claim. So we may put the centre of the square at 0 and take $a = 1$, $b = i$, $c = -1$, $d = -i$. The vertices then run counterclockwise, and the inside of the square is on the left of the path $A \to B$. So $A$, $B$, $K$ run counterclockwise, and @prop:cxg-equilateral (a) gives $a + \omega b + \omega^2 k = 0$. Multiply by $\omega$ and use $\omega^3 = 1$:
$$ k = -\omega a - \omega^2 b = -\omega - \omega^2 i = -t(1 + i), \qquad t = \frac{\sqrt3 - 1}{2} . $$
The same rule for $B$, $C$, $L$ gives $l = -\omega b - \omega^2 c = i(-\omega a - \omega^2 b) = ik$, since $b = ia$ and $c = ib$. In the same way $m = ik\,i = -k$ and $n = -ik$.

Now take the midpoints of $KL$, $AK$ and $BK$. Since $(1 + i)^2 = 2i$,
$$ \frac{k + l}{2} = \frac{(1 + i)k}{2} = -ti = t e^{i270^\circ} . $$
Next, $(1 + k)/2 = \bigl((3 - \sqrt3) - (\sqrt3 - 1)i\bigr)/4$. Its real part is $\sqrt3$ times the negative of its imaginary part, and its squared modulus is $(16 - 8\sqrt3)/16 = t^2$. So $(a + k)/2 = te^{-i30^\circ} = te^{i330^\circ}$. In the same way $(b + k)/2 = \bigl(-(\sqrt3 - 1) + (3 - \sqrt3)i\bigr)/4 = te^{i120^\circ}$.

A product with $i^j$ adds $90^\circ j$ to the argument. The midpoints of $LM$, $MN$, $NK$ are $i$, $i^2$, $i^3$ times the midpoint of $KL$. In the same way the midpoints of $BL$, $CM$, $DN$ come from $AK$, and those of $CL$, $DM$, $AN$ come from $BK$. So the twelve midpoints are $t e^{i\varphi}$ for these angles:

| From | $j = 0$ | $j = 1$ | $j = 2$ | $j = 3$ |
|---|---|---|---|---|
| $KL$, $LM$, $MN$, $NK$ | $270^\circ$ | $0^\circ$ | $90^\circ$ | $180^\circ$ |
| $AK$, $BL$, $CM$, $DN$ | $330^\circ$ | $60^\circ$ | $150^\circ$ | $240^\circ$ |
| $BK$, $CL$, $DM$, $AN$ | $120^\circ$ | $210^\circ$ | $300^\circ$ | $30^\circ$ |

These are the twelve multiples of $30^\circ$, each once. So the midpoints are the points $t e^{i30^\circ j}$ for $j = 0, 1, \dots, 11$. By @eq:uni-polygon with $n = 12$, the centre 0 and the vertex $t$, they are the vertices of a regular polygon with twelve sides (@fig:cxg-imo1977).
:::
:::

::: figure fig:cxg-imo1977 {fig=g24-cxg-imo1977 width=0.6}
The square $ABCD$ with the inner equilateral triangles and the twelve midpoints. They are the vertices of a regular polygon with the centre $O$ and the radius $t = (\sqrt3 - 1)/2$, for the half diagonal 1.
:::

Here the symmetry did nine of the twelve cases for us.

## Ratios of angles

::: example ex:cxg-imo2020 (IMO 2020, Problem 1)
The point $P$ is inside the convex quadrilateral $ABCD$, and
$$ \angle PAD : \angle PBA : \angle DPA = 1 : 2 : 3 = \angle CBP : \angle BAP : \angle BPC . $$
Prove that three lines meet at one point: the internal bisectors of the angles $\angle ADP$ and $\angle PCB$, and the perpendicular bisector of the segment $AB$.

*The search.* The angle $\angle PBA$ is an inscribed angle in the triangle $ABP$. Twice it is a central angle at the circumcentre $O$ of $ABP$. And $O$ is on the perpendicular bisector of $AB$. So we guess that $O$ is the common point, and that $O$ is the midpoint of an arc $AP$ of the circle $APD$.

::: proof
Put $\alpha = \angle PAD$ and $\beta = \angle CBP$. Then $\angle PBA = 2\alpha$ and $\angle DPA = 3\alpha$, and $\angle BAP = 2\beta$ and $\angle BPC = 3\beta$. Let $O$ be the circumcentre of $ABP$. We show that $O$ is on the bisector of $\angle ADP$.

The angles of the triangle $APD$ are $\alpha$, $3\alpha$ and $\angle ADP = 180^\circ - 4\alpha$. So $4\alpha < 180^\circ$, and $\angle ABP = 2\alpha < 90^\circ$. If $O$ were on $AP$, the angle at $B$ would be $90^\circ$ by @cor:cir-semicircle. If $O$ and $B$ were on opposite sides of $AP$, it would be $180^\circ - \frac12\angle AOP > 90^\circ$ by @thm:cir-inscribed (b). So $O$ and $B$ are on the same side of $AP$, and $\angle AOP = 2\angle ABP = 4\alpha$ by @thm:cir-inscribed (a).

The point $P$ is inside the convex quadrilateral, so it is inside the angle $\angle DAB$. Thus $B$ and $D$ are on opposite sides of the line $AP$, and so are $O$ and $D$. By @lem:dan-orientation (b), the triples $A, O, P$ and $A, D, P$ run in opposite senses. Let $s = 1$ if $A$, $O$, $P$ run clockwise, and $s = -1$ if not. By @prop:dan-signed,
$$ \measuredangle AOP \equiv 4s\alpha, \qquad \measuredangle ADP \equiv -s(180^\circ - 4\alpha) \equiv 4s\alpha . $$
Both $O$ and $D$ are off the line $AP$, so $A$, $O$, $P$, $D$ are on one circle by @thm:dan-concyclic. On this circle, $O$ is on the perpendicular bisector of $AP$, because $\lvert OA \rvert = \lvert OP \rvert$. And $O$ is on the other side of $AP$ from $D$. By @thm:cyq-arc-midpoint for the triangle $DAP$, the point $O$ is on the bisector of the angle at $D$.

The same argument with $B$ and $A$ exchanged and $C$ in place of $D$ uses the triangle $BPC$ with the angles $\beta$, $3\beta$ and $180^\circ - 4\beta$, and the acute angle $\angle BAP = 2\beta$. It shows that $O$ is on the bisector of $\angle PCB$. Finally $\lvert OA \rvert = \lvert OB \rvert$, so $O$ is on the perpendicular bisector of $AB$. So all three lines pass through $O$.
:::
:::

Now try the same problem with complex numbers. Take the circle $ABP$ as the unit circle, so $o = 0$, and, after a turn and if needed a reflection, put $a = e^{-2i\alpha}$ and $p = e^{2i\alpha}$. The line $AP$ is then the vertical line $x = \cos 2\alpha$. The point $B$ is on the arc to its left, and $D$ is to its right. The ray from $A$ to $D$ is the ray $AP$ turned clockwise through $\alpha$, and the ray from $P$ to $D$ is the ray $PA$ turned counterclockwise through $3\alpha$. So $d - a = s\,ie^{-i\alpha}$ and $d - p = -r\,ie^{3i\alpha}$ for some $r, s > 0$. For the points $A$, $P$, $O$, $D$, the number of @thm:cxg-concyclic is
$$ k = \frac{(o - a)(d - p)}{(o - p)(d - a)} = \frac{a}{p}\cdot\frac{-r\,ie^{3i\alpha}}{s\,ie^{-i\alpha}} = e^{-4i\alpha}\Bigl(-\frac{r}{s}\Bigr)e^{4i\alpha} = -\frac{r}{s} . $$
It is real, so the four points are concyclic, and the rest is as before.

This works, but to place $a$ and $p$ we needed the central angle $4\alpha$ and the side of $B$, and to write $d$ we needed the side of $D$. This is the work of the second paragraph of the proof by angles and of the start of the third. The number $k$ only restates the line with $\measuredangle AOP$ and $\measuredangle ADP$. The placement also fits only the bisector at $D$, and the bisector at $C$ needs a second one. Ratios of angles are a sign against complex numbers (@sec:cxg-choice), and this problem shows it.

::: check chk:cxg-olympiad
1. In @ex:cxg-imo1977, find the radius $t$ for a square with the side 2.
2. In @ex:cxg-imo2020, why can the angle $\angle PAD$ not be $50^\circ$?
:::
