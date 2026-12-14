---
title: Solutions
---

## Check yourself

::: answer chk:moves-and-arrows
1. Yes. Both go 3 steps left and 2 steps down.
2. $\overrightarrow{AB} = \overrightarrow{DC}$ and $\overrightarrow{AD} = \overrightarrow{BC}$ are true. $\overrightarrow{AB} = \overrightarrow{CD}$ is false: $\overrightarrow{CD}$ points the other way.
3. $\overrightarrow{PQ} = \overrightarrow{RS}$, by @prop:equal-arrows-midpoint with the points $P$, $Q$, $R$, $S$ in the roles of $A$, $B$, $C$, $D$.
:::

::: answer chk:adding-arrows
1. $\overrightarrow{PP} = \mathbf{0}$.
2. $\overrightarrow{AB}$, by @eq:difference.
3. 10 N, since $\sqrt{6^2 + 8^2} = 10$.
4. No. Let $\lVert \mathbf{u} \rVert = 2$ and $\lVert \mathbf{v} \rVert = 5$. The arrows of $\mathbf{u}$, $\mathbf{v}$ and $\mathbf{u} + \mathbf{v}$ head to tail form a triangle (possibly flat), so $5 \le 2 + \lVert \mathbf{u} + \mathbf{v} \rVert$, and the sum has length at least 3.
:::

::: answer chk:stretching-arrows
1. $\lVert -3\mathbf{v} \rVert = 6$ and $\lVert \tfrac{1}{4}\mathbf{v} \rVert = \tfrac{1}{2}$.
2. Yes: $2\mathbf{u} - 6\mathbf{v} = -2(-\mathbf{u} + 3\mathbf{v})$.
3. $-\mathbf{u} + 9\mathbf{v}$.
4. On the line $AB$, on the side of $A$ away from $B$, twice as far from $A$ as $B$ is.
:::

::: answer chk:combinations
1. $\mathbf{u} + 1.5\,\mathbf{v}$.
2. $a - 1 = 3$ and $2 = b$, so $a = 4$ and $b = 2$, by the uniqueness in @thm:two-directions.
3. $\tfrac{1}{2}(\mathbf{b} + \mathbf{c})$.
4. $\sqrt{5^2 - 3^2} = 4$ km/h.
:::

## Exercises

::: solution exr:read-arrows-grid
(a) $\overrightarrow{GH} = -\overrightarrow{AB}$: it goes 3 left and 2 down, the opposite move.

(b) No. By @prop:collinear-points, the arrows from $A$ of the multiples of $\overrightarrow{AB}$ end on the line $AB$, whose grid points are 3 right and 2 up, 6 right and 4 up, and so on. The arrow of $\overrightarrow{EF}$ from $A$ ends 2 right and 3 up, which is not on this line.

(c) $X$ is 2 steps right and 3 steps up from $A$.
:::

::: solution exr:vector-or-point
(a) A point. (b) A vector: the walk has a length and a direction, and it can start anywhere. (c) A number. (d) A vector. (e) A point. (f) A vector. (g) A point. (h) A vector.

A checker looks for the reason in (b) and (h): a move does not say where it starts.
:::

::: solution exr:simplify-sums
(a) $\overrightarrow{AD}$, by the triangle rule twice.

(b) $\overrightarrow{CB}$, by @eq:difference with $A$ in the role of $O$.

(c) Reorder: $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \overrightarrow{AA} = \mathbf{0}$.

(d) $\overrightarrow{OA} - \overrightarrow{OB} = \overrightarrow{BA}$, and $\overrightarrow{BA} + \overrightarrow{AC} = \overrightarrow{BC}$.
:::

::: solution exr:solve-for-x
Subtract $\mathbf{u}$ from both sides: $2\mathbf{x} = 4\mathbf{u} - 3\mathbf{v}$. Multiply by $\tfrac{1}{2}$: $\mathbf{x} = 2\mathbf{u} - \tfrac{3}{2}\mathbf{v}$. Check: $2(2\mathbf{u} - \tfrac{3}{2}\mathbf{v}) + \mathbf{u} = 4\mathbf{u} - 3\mathbf{v} + \mathbf{u} = 5\mathbf{u} - 3\mathbf{v}$.
:::

::: solution exr:hexagon-vectors
The six triangles $OAB$, $OBC$, ... are equilateral, so $OABC$ is a rhombus and so a parallelogram. By the parallelogram rule, $\overrightarrow{OA} + \overrightarrow{OC} = \overrightarrow{OB}$, so $\overrightarrow{OC} = \mathbf{v} - \mathbf{u}$. By @eq:difference, $\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA} = \mathbf{v} - \mathbf{u}$. The vertex $D$ is opposite $A$, so $\overrightarrow{OD} = -\mathbf{u}$ and $\overrightarrow{AD} = -\mathbf{u} - \mathbf{u} = -2\mathbf{u}$. The vertex $E$ is opposite $B$, so $\overrightarrow{OE} = -\mathbf{v}$ and $\overrightarrow{EC} = \overrightarrow{OC} - \overrightarrow{OE} = 2\mathbf{v} - \mathbf{u}$.
:::

::: solution exr:quadrilateral-midpoints
Fix a point $O$ and write $\mathbf{a}$, $\mathbf{b}$, $\mathbf{c}$, $\mathbf{d}$ for the arrows from $O$ to $A$, $B$, $C$, $D$. By @eq:midpoint and @eq:difference,
$$ \overrightarrow{PQ} = \tfrac{1}{2}(\mathbf{b} + \mathbf{c}) - \tfrac{1}{2}(\mathbf{a} + \mathbf{b}) = \tfrac{1}{2}(\mathbf{c} - \mathbf{a}), \qquad \overrightarrow{SR} = \tfrac{1}{2}(\mathbf{c} + \mathbf{d}) - \tfrac{1}{2}(\mathbf{d} + \mathbf{a}) = \tfrac{1}{2}(\mathbf{c} - \mathbf{a}). $$
So $\overrightarrow{PQ} = \overrightarrow{SR}$. Both are also $\tfrac{1}{2}\overrightarrow{AC}$, so the two sides $PQ$ and $SR$ are parallel to the diagonal $AC$.
:::

::: solution exr:collinear-check
$\overrightarrow{AC} = \overrightarrow{OC} - \overrightarrow{OA} = 2\mathbf{a} - 2\mathbf{b} = -2(\mathbf{b} - \mathbf{a}) = -2\overrightarrow{AB}$. By @prop:collinear-points, $C$ is on the line $AB$. Since $t = -2 < 0$, the point $C$ is on the side of $A$ away from $B$, and $AC = 2AB$.
:::

::: solution exr:ratio-point
Since $AP : PB = 1 : 2$, the point $P$ is one third of the way from $A$ to $B$, so $\overrightarrow{AP} = \tfrac{1}{3}\overrightarrow{AB}$. Then
$$ \overrightarrow{OP} = \overrightarrow{OA} + \tfrac{1}{3}\left(\overrightarrow{OB} - \overrightarrow{OA}\right) = \tfrac{2}{3}\overrightarrow{OA} + \tfrac{1}{3}\overrightarrow{OB}. $$
For $AP : PB = m : n$, the same steps with $\overrightarrow{AP} = \tfrac{m}{m + n}\overrightarrow{AB}$ give $\overrightarrow{OP} = \tfrac{n}{m + n}\overrightarrow{OA} + \tfrac{m}{m + n}\overrightarrow{OB}$. Note that the number in front of $\overrightarrow{OA}$ belongs to the far part $n$.
:::

::: solution exr:four-points-identity
Move the right side to the left: $\overrightarrow{AB} + \overrightarrow{CD} - \overrightarrow{AD} - \overrightarrow{CB} = \overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DA}$, which is a closed path and equals $\mathbf{0}$ by @ex:closed-path.
:::

::: solution exr:river-time
(a) The boat moves across at 5 km/h, so the crossing takes $0.6 / 5 = 0.12$ h, which is 7.2 minutes. In this time the water carries it $3 \times 0.12 = 0.36$ km, so it lands 360 m downstream.

(b) As in @ex:river-heading, the heading makes an angle $\theta$ with the bank, upstream, with $\cos\theta = \tfrac{3}{5}$, so $\theta \approx 53.1^\circ$. The boat crosses at $\sqrt{5^2 - 3^2} = 4$ km/h, and the crossing takes $0.6 / 4 = 0.15$ h, which is 9 minutes.
:::

::: solution exr:zero-multiple
By @eq:length-of-multiple, $\lVert t\mathbf{v} \rVert = |t| \, \lVert \mathbf{v} \rVert$. The only vector of length $0$ is $\mathbf{0}$. So $t\mathbf{v} = \mathbf{0}$ exactly when $|t| \, \lVert \mathbf{v} \rVert = 0$, that is, when $t = 0$ or $\lVert \mathbf{v} \rVert = 0$, and the second means $\mathbf{v} = \mathbf{0}$.
:::

::: solution exr:centroid-sum
In @thm:medians-meet the point $O$ can be any point. Take $O = G$: then $\overrightarrow{GG} = \tfrac{1}{3}(\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC})$, and $\overrightarrow{GG} = \mathbf{0}$. Multiply by 3.
:::

::: hint exr:cevians-meet
Let $\mathbf{a} = \overrightarrow{OA}$ and $\mathbf{b} = \overrightarrow{OB}$. Write $\overrightarrow{OP}$ in two ways: once with $\overrightarrow{BP} = s\overrightarrow{BM}$, once with $\overrightarrow{AP} = r\overrightarrow{AN}$. Then compare the numbers in front of $\mathbf{a}$ and of $\mathbf{b}$.
:::

::: solution exr:cevians-meet
With the hint, $\overrightarrow{OP} = \mathbf{b} + s(\tfrac{1}{2}\mathbf{a} - \mathbf{b}) = \tfrac{s}{2}\mathbf{a} + (1 - s)\mathbf{b}$ and $\overrightarrow{OP} = \mathbf{a} + r(\tfrac{2}{3}\mathbf{b} - \mathbf{a}) = (1 - r)\mathbf{a} + \tfrac{2r}{3}\mathbf{b}$. The vectors $\mathbf{a}$ and $\mathbf{b}$ are not parallel, since $OAB$ is a triangle, so by @thm:two-directions $\tfrac{s}{2} = 1 - r$ and $1 - s = \tfrac{2r}{3}$. Then $r = 1 - \tfrac{s}{2}$ and $1 - s = \tfrac{2}{3} - \tfrac{s}{3}$, so $s = \tfrac{1}{2}$ and $r = \tfrac{3}{4}$. So $P$ is the midpoint of $BM$, with $BP : PM = 1 : 1$, and $AP : PN = 3 : 1$.
:::

::: hint exr:trapezium-midline
Write $\overrightarrow{MN}$ twice, once along $M$, $A$, $B$, $N$ and once along $M$, $D$, $C$, $N$, and add.
:::

::: solution exr:trapezium-midline
By the triangle rule, $\overrightarrow{MN} = \overrightarrow{MA} + \overrightarrow{AB} + \overrightarrow{BN}$ and $\overrightarrow{MN} = \overrightarrow{MD} + \overrightarrow{DC} + \overrightarrow{CN}$. Since $M$ and $N$ are midpoints, $\overrightarrow{MA} + \overrightarrow{MD} = \mathbf{0}$ and $\overrightarrow{BN} + \overrightarrow{CN} = \mathbf{0}$. Adding gives $2\overrightarrow{MN} = \overrightarrow{AB} + \overrightarrow{DC}$. In the trapezium, $AB$ and $DC$ are parallel and point the same way, so $\overrightarrow{DC} = k\overrightarrow{AB}$ with $k > 0$. Then $\overrightarrow{MN} = \tfrac{1 + k}{2}\overrightarrow{AB}$, which is parallel to $AB$, with length $\tfrac{1}{2}(AB + k \, AB) = \tfrac{1}{2}(AB + DC)$.
:::

::: hint exr:three-forces
Draw the three forces head to tail.
:::

::: solution exr:three-forces
Call the forces $\mathbf{f}_1$, $\mathbf{f}_2$, $\mathbf{f}_3$, of 3 N, 4 N and 5 N. Draw them head to tail from a point $A$: $\mathbf{f}_1 = \overrightarrow{AB}$, $\mathbf{f}_2 = \overrightarrow{BC}$, $\mathbf{f}_3 = \overrightarrow{CD}$. The sum is $\overrightarrow{AD} = \mathbf{0}$, so $D = A$ and $ABC$ is a triangle with sides 3, 4 and 5. Since $3^2 + 4^2 = 5^2$, the converse of the theorem of Pythagoras gives a right angle at $B$. The angle between $\mathbf{f}_1$ and $\mathbf{f}_2$, drawn from one point, is $180^\circ$ minus the angle $ABC$ of the triangle, and so it is also $90^\circ$. A checker looks for this last step: the angle of the triangle at $B$ is between $\overrightarrow{BA} = -\mathbf{f}_1$ and $\overrightarrow{BC} = \mathbf{f}_2$.
:::

::: hint exr:polygon-sum
Turn the whole figure about $O$ by $360^\circ / n$. What happens to each arrow $\overrightarrow{OA_k}$, and so to the sum?
:::

::: solution exr:polygon-sum
Let $\mathbf{s}$ be the sum, drawn from $O$. A turn about $O$ by $360^\circ / n$ moves $A_k$ to $A_{k + 1}$ (and $A_n$ to $A_1$). A turn about $O$ moves parallelograms to parallelograms, so by the parallelogram rule it moves the arrow from $O$ of a sum to the sum of the turned arrows. The turned arrows are the arrows $\overrightarrow{OA_k}$ again, in another order, so the arrow of $\mathbf{s}$ from $O$ is turned to itself. A turn by an angle between $0^\circ$ and $360^\circ$ moves every point other than $O$, so the end of this arrow is $O$ and $\mathbf{s} = \mathbf{0}$.
:::

::: hint exr:swimmer-drift
Draw the current $\mathbf{c}$ from the start $P$ to a point $C$. The end of $\mathbf{h} + \mathbf{c}$ lies on the circle with centre $C$ and radius 2. The landing point is least downstream when the path from $P$ is as steep as possible, that is, when it touches this circle.
:::

::: solution exr:swimmer-drift
With the hint, the steepest path from $P$ touches the circle at a point $T$. The radius $CT$ is the arrow of $\mathbf{h}$, and it is perpendicular to the path $PT$, which is the arrow of $\mathbf{h} + \mathbf{c}$. In the right triangle $PTC$, the hypotenuse is $PC = 3$ and the side $CT$ is 2. The heading $\mathbf{h}$ makes the angle $\theta$ with the bank, upstream, where $\cos\theta = \tfrac{2}{3}$, so $\theta \approx 48.2^\circ$. The swimmer then drifts $\sqrt{5}/2 \approx 1.12$ times the width of the river downstream.
:::

::: hint exr:ceva-vectors
Let $P$ be the point where $BE$ and $CF$ meet, and write $\mathbf{b} = \overrightarrow{AB}$, $\mathbf{c} = \overrightarrow{AC}$. Find $\overrightarrow{AP}$ in terms of $\mathbf{b}$ and $\mathbf{c}$ as in @exr:cevians-meet. The line $AP$ meets $BC$ at the point $D'$ with $BD' : D'C$ equal to the number in front of $\mathbf{c}$ divided by the number in front of $\mathbf{b}$; you should find $\tfrac{1}{qr}$. The three segments meet at one point exactly when $D' = D$.
:::
