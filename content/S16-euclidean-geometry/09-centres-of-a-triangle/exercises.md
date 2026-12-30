---
title: Exercises
---

::: exercise exr:ctr-match {level=1}
Name the centre of the triangle $ABC$ that answers each question, and the three lines that meet there.

(a) Where should a well be dug so that it is equally far from three villages at $A$, $B$ and $C$?

(b) Where is the centre of the largest round pond in a field of the shape $ABC$?

(c) Where does a card triangle balance on a pencil?

(d) Where do the three folds of the front matter meet?
:::

::: exercise exr:ctr-right-numbers {level=1}
A triangle $ABC$ has a right angle at $C$, with $CA = 9$ cm and $CB = 12$ cm.

(a) Find the hypotenuse and the circumradius.

(b) Where is the orthocentre?

(c) Find the distance from $C$ to the centroid.

(d) Find the inradius.
:::

::: exercise exr:ctr-median-lengths {level=1}
In a triangle $ABC$ with centroid $G$, the medians are $AD$, $BE$ and $CF$.

(a) If $AG = 10$ cm, find $GD$ and $AD$.

(b) If $GE = 2.5$ cm, find $BE$.

(c) If $CF = 13.5$ cm, find $CG$.
:::

::: exercise exr:ctr-inradius-numbers {level=1}
Find the inradius of the triangle with the sides

(a) 5 cm, 12 cm and 13 cm;

(b) 13 cm, 14 cm and 15 cm, whose area is $84\ \text{cm}^2$;

(c) 6 cm, 6 cm and 6 cm, whose area is $9\sqrt{3}\ \text{cm}^2$.
:::

::: exercise exr:ctr-draw {level=1}
Draw a triangle with the sides 6 cm, 7 cm and 8 cm with a ruler and compasses. Construct the circumcentre $O$ from two perpendicular bisectors, the centroid $G$ from two medians and the orthocentre $H$ from two altitudes. Measure $OG$ and $GH$, and compare their ratio with @thm:ctr-euler-line. Then draw the third line of each kind as a check.
:::

::: exercise exr:ctr-folds {level=1}
Cut a triangle out of paper.

(a) Fold $A$ onto $B$ and crease. Which line of the triangle is the crease? Do the same for $B$ and $C$, and for $C$ and $A$. Which centre do you get?

(b) Fold through $A$ so that the side $AB$ falls along the side $AC$. Which line is the crease? Which centre do the three creases of this kind give?

(c) How can you fold the three medians?
:::

::: exercise exr:ctr-euler-coordinates {level=2}
Let $A = (0, 0)$, $B = (8, 0)$ and $C = (2, 6)$.

(a) Find the centroid $G$.

(b) Find the circumcentre $O$ as the meeting point of the perpendicular bisectors of $AB$ and $AC$.

(c) Find the orthocentre $H$ as the meeting point of the altitudes from $C$ and from $A$.

(d) Check that $O$, $G$ and $H$ lie on one line and that $GH = 2\,OG$.
:::

::: exercise exr:ctr-collinear {level=2}
Let $A$, $B$ and $C$ be three different points on a line $\ell$. Chapter 8 shows with @cor:cir-line-twice that no circle passes through all three. Prove it again with the perpendicular bisectors of $AB$ and $BC$.
:::

::: exercise exr:ctr-right-converse {level=2}
In a triangle $ABC$, the circumcentre $O$ is the midpoint of $AB$. Then $\angle C = 90^\circ$ by @cor:cir-semicircle (a). Prove it again without circles: use the isosceles triangles $OAC$ and $OBC$.
:::

::: exercise exr:ctr-six-triangles {level=2}
The three medians cut a triangle $ABC$ into six small triangles. Prove that the six triangles have the same area. Start with the triangles $GBD$ and $GDC$, which have equal bases and the same height.
:::

::: exercise exr:ctr-median-strips {level=2}
In the triangle $ABC$ with the median $AD$, a line parallel to $BC$ meets $AB$ at $P$, $AC$ at $Q$ and $AD$ at $R$. Prove that $PR = RQ$. This is the step about the strips in @rem:ctr-balance.
:::

::: exercise exr:ctr-centroid-mean {level=2}
Let $A = (x_1, y_1)$, $B = (x_2, y_2)$ and $C = (x_3, y_3)$. Use the midpoint $D$ of $BC$ and the fact that $G$ is two thirds of the way from $A$ to $D$ to prove that
$$ G = \left( \tfrac{1}{3}(x_1 + x_2 + x_3), \ \tfrac{1}{3}(y_1 + y_2 + y_3) \right) . $$
:::

::: exercise exr:ctr-obtuse-h {level=2}
Let $\angle C$ of the triangle $ABC$ be obtuse, and let $P$ be the foot of the altitude from $A$ on the line $BC$. Prove that $P$ lies on the ray opposite to $CB$, so that $P$ is not on the side $BC$. Use @cor:pll-one-obtuse.
:::

::: exercise exr:ctr-incentre-euler {level=2}
Let $AB = AC$ in a triangle $ABC$ that is not equilateral. Prove that the incentre lies on the Euler line.
:::

::: exercise exr:ctr-student-gap {level=2}
A student proves @thm:ctr-incentre in this way: "The bisectors of $\angle B$ and $\angle C$ meet at $I$. By @thm:iso-angle-bisector (a), $I$ is equally far from the three sides. By @thm:iso-angle-bisector (b), $I$ is on the bisector of $\angle A$." The student draws a triangle with $\angle A = 120^\circ$. What does the student have to check before using part (b) at $A$? Why can a foot of a point in the interior of an angle of $120^\circ$ fall outside the arms? Is the conclusion of the student still true? How does the proof in the text avoid the check?
:::

::: exercise exr:ctr-circumcentre-position {level=3}
Let $O$ be the circumcentre of a triangle $ABC$, and suppose that $O$ is not on the line $AB$. Use the inscribed angle theorem (@thm:cir-inscribed) to prove: if $\angle C < 90^\circ$, then $C$ and $O$ are on the same side of the line $AB$; if $\angle C > 90^\circ$, they are on opposite sides. Deduce that the circumcentre of an acute triangle is inside it.
:::

::: exercise exr:ctr-centroid-parallelogram {level=3}
Give a second proof that the medians $BE$ and $CF$ meet at a point $G$ with $BG = 2\,GE$. Let $P$ and $Q$ be the midpoints of $GB$ and $GC$. Show with the midpoint theorem that $FE$ and $PQ$ are both parallel to $BC$ and half as long, and that $FPQE$ is a parallelogram; you may assume that $FPQE$ is convex. Then use its diagonals.
:::

::: exercise exr:ctr-orthocentre-swap {level=3}
Let $H$ be the orthocentre of the acute triangle $ABC$. Prove that $A$ is the orthocentre of the triangle $HBC$. What are the orthocentres of the triangles $HCA$ and $HAB$?
:::

::: exercise exr:ctr-equal-centres {level=3}
Prove that a triangle is equilateral in each of these cases.

(a) The centroid and the orthocentre are the same point.

(b) The circumcentre and the orthocentre are the same point.

(c) The incentre and the centroid are the same point.
:::

::: exercise exr:ctr-tangent-lengths {level=3}
Let the incircle of $ABC$ touch the sides $BC$, $CA$, $AB$ at $X$, $Y$, $Z$, and write $a = BC$, $b = CA$, $c = AB$ and $s = \tfrac{1}{2}(a + b + c)$.

(a) Prove that $AY = AZ$, $BZ = BX$ and $CX = CY$.

(b) Prove that $AY = s - a$, and find $BX$ and $CX$ in the same way.

(c) For the triangle with the sides 5, 12 and 13, find the three pieces of each side.
:::

::: exercise exr:ctr-largest-circle {level=3}
Let $P$ be a point inside the triangle $ABC$, with the distances $d_a$, $d_b$, $d_c$ to the lines $BC$, $CA$, $AB$. Prove that $a\, d_a + b\, d_b + c\, d_c = 2 \operatorname{area}(ABC)$. Conclude that if a circle with the centre $P$ and the radius $\rho$ lies inside the triangle, then $\rho \le r$. So the incircle is the largest circle inside the triangle.
:::

::: exercise exr:ctr-nine-point {level=4}
Let $ABC$ be a triangle with orthocentre $H$, and let $D$, $E$, $F$ be the midpoints of $BC$, $CA$, $AB$. Let $K$, $L$, $M$ be the midpoints of $AH$, $BH$, $CH$. Assume that $H$ is not a vertex.

(a) Prove that $FEML$ is a rectangle. Use the midpoint theorem in the triangles $ABC$, $HBC$ and $ABH$.

(b) Prove in the same way that $DFKM$ is a rectangle.

(c) The two rectangles have the common diagonal $FM$. Conclude that $D$, $E$, $F$, $K$, $L$, $M$ lie on the circle whose diameter is $FM$, and that $DK$ is also a diameter.

(d) Let $P$ be the foot of the altitude from $A$. Use @prop:ctr-right-triangle in the triangle $KPD$ to prove that $P$ lies on the same circle. The other two feet follow in the same way.

(e) The proof of @thm:ctr-euler-line gives $AH \parallel OD$ and $AH = 2\,OD$ when $O$ is not on the line $AD$. Use the parallelograms $AKDO$ and $KHDO$ to prove that the centre of the circle is the midpoint of $OH$ and that its radius is $\tfrac{1}{2} R$.
:::

## Talk about it

1. A friend draws ten triangles, and in each the three medians seem to meet. Discuss what the drawings show and what they cannot show. Use @pit:ctr-drawing.
2. Explain to a partner why the proof of @thm:ctr-orthocentre needs the parallel axiom, and which step of the proof of @thm:ctr-circumcentre needs it as well.
3. Project: draw a large acute triangle on a sheet of A3 paper, and mark the four centres and the nine-point circle. Then move one vertex step by step until the triangle becomes obtuse, and record how each centre moves.
