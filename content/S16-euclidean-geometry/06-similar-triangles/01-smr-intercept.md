---
title: The intercept theorem
---

Draw a triangle $ABC$ and a line parallel to $BC$ that cuts the side $AB$ at $D$ and the side $AC$ at $E$ (@fig:smr-intercept (a)). Measure the four pieces. You find that $AD : DB$ and $AE : EC$ are equal, up to the error of your ruler. This section proves it.

::: figure fig:smr-intercept {fig=s16-smr-intercept width=0.79}
(a) The line $DE$ is parallel to $BC$. (b) The triangles $BDE$ and $CDE$ have the same base $DE$, and $B$ and $C$ are on a line parallel to it, so they have the same area.
:::

## A first proof for fractions

Suppose that $AD : DB = 2 : 3$. Cut $AB$ into 5 equal pieces, so that $D$ is the end of the second piece, and draw the line through each cut point parallel to $BC$. By the theorem on equal intercepts (@thm:pgm-equal-intercepts), these parallels cut $AC$ into 5 equal pieces too. The parallel through $D$ is the line $DE$, because there is only one parallel to $BC$ through $D$ (@def:pll-axiom-parallel). So $E$ is the end of the second piece on $AC$, and $AE : EC = 2 : 3$.

The same argument works when $AD : DB = m : n$ for any whole numbers $m$ and $n$: cut $AB$ into $m + n$ equal pieces. But the ratio $AD : DB$ need not be a fraction. If $AD$ is the diagonal of a square and $DB$ is its side, then $AD : DB = \sqrt{2} : 1$, and $\sqrt{2}$ is not a fraction. Then no piece fits a whole number of times into both $AD$ and $DB$, and the argument has nothing to cut with. We need a proof that works for every ratio. Euclid found one with areas.

## Areas of triangles

We write $\operatorname{area}(ABC)$ for the area of the triangle $ABC$. From S7, Chapter 7, we use two facts about area. The area of a triangle is half its base times its height, and the area of a shape cut into two pieces is the sum of the areas of the pieces. Chapter 10 takes the second fact as an axiom of area and proves the first from the axioms. That proof does not use this chapter, so we may use the formula here without a circle.

The first consequence compares two triangles with the same height.

::: lemma lem:smr-same-height (Triangles with the same height)
If the triangles $PQR$ and $PQ'R'$ have their bases $QR$ and $Q'R'$ on one line $\ell$, and $P$ is not on $\ell$, then
$$ \frac{\operatorname{area}(PQR)}{\operatorname{area}(PQ'R')} = \frac{QR}{Q'R'} . $$
:::

::: proof
Let $h$ be the distance from $P$ to $\ell$. It is the height of both triangles, so $\operatorname{area}(PQR) = \tfrac{1}{2} \cdot QR \cdot h$ and $\operatorname{area}(PQ'R') = \tfrac{1}{2} \cdot Q'R' \cdot h$. Divide the first equation by the second, and the factor $\tfrac{1}{2} h$ cancels.
:::

The second consequence is the one that S7 showed with three leaning triangles: triangles on one base with their tops on a parallel to the base have the same area. The heights are equal because the two perpendiculars from the tops to the base line and the two parallels make a rectangle, and opposite sides of a rectangle are equal (@thm:pgm-properties).

## The theorem

::: theorem thm:smr-intercept (The intercept theorem)
Let $ABC$ be a triangle, let $D$ be a point of the side $AB$ and $E$ a point of the side $AC$, other than the vertices. If $DE$ is parallel to $BC$, then
$$ \frac{AD}{AB} = \frac{AE}{AC} \quad \text{and} \quad \frac{AD}{DB} = \frac{AE}{EC} . $$
:::

::: proof
Look at the triangles $ADE$ and $ABE$. Their bases $AD$ and $AB$ are on the line $AB$, and they have the common vertex $E$, so @lem:smr-same-height gives
$$ \frac{\operatorname{area}(ADE)}{\operatorname{area}(ABE)} = \frac{AD}{AB} . $$
In the same way the triangles $ADE$ and $ACD$ have their bases $AE$ and $AC$ on the line $AC$ and the common vertex $D$, so
$$ \frac{\operatorname{area}(ADE)}{\operatorname{area}(ACD)} = \frac{AE}{AC} . $$
Now we show that the two denominators are equal. The segment $DE$ cuts the triangle $ABE$ into the triangles $ADE$ and $BDE$, and it cuts the triangle $ACD$ into the triangles $ADE$ and $CDE$. The triangles $BDE$ and $CDE$ in @fig:smr-intercept (b) have the same base $DE$, and their tops $B$ and $C$ are on the line $BC$, which is parallel to $DE$. So they have the same height and the same area. Then
$$ \operatorname{area}(ABE) = \operatorname{area}(ADE) + \operatorname{area}(BDE) = \operatorname{area}(ADE) + \operatorname{area}(CDE) = \operatorname{area}(ACD) . $$
The two fractions have the same numerator and the same denominator, so $AD / AB = AE / AC$.

For the second equation, write $AB = AD + DB$ and $AC = AE + EC$; this uses that $D$ is between $A$ and $B$, and $E$ between $A$ and $C$. Take the reciprocals of the first equation: $(AD + DB)/AD = (AE + EC)/AE$, that is, $1 + DB/AD = 1 + EC/AE$. Subtract 1 and take reciprocals again.
:::

Nothing in this proof asks whether the ratio is a fraction. The areas are numbers, and we only divide one number by another.

::: remark rem:smr-not-fractions (Ratios that are not fractions)
Why do we care about ratios like $\sqrt{2}$, when no ruler can tell $\sqrt{2}$ from $1.4142$? Because the theorem is a statement about all triangles, and a proof must cover them all. The first proof covers the ratios that are fractions. One can finish it with a squeeze. If $AD : DB$ lies between two fractions, then $AE : EC$ lies between the same two fractions. With fractions closer and closer together, the two ratios must be equal. The Greek mathematician Eudoxus made this idea exact, and it is the theory of Book V of Euclid (@joyce1996v). The proof with areas hides the squeeze inside the area formula. For a triangle whose sides are not fractions of a unit, the formula $\tfrac{1}{2} \cdot \text{base} \cdot \text{height}$ itself needs the real numbers, and Chapter 10 proves it from the area axioms.
:::

## The third side

The theorem speaks about the two sides that the parallel cuts. The parallel $DE$ itself is in the same ratio to the third side.

::: corollary cor:smr-intercept-third (The third side)
In @thm:smr-intercept, also
$$ \frac{DE}{BC} = \frac{AD}{AB} . $$
:::

::: proof
Draw the line through $E$ parallel to $AB$, and let it meet $BC$ at $F$ (@fig:smr-third-ratio). The quadrilateral $BDEF$ has both pairs of opposite sides parallel, so it is a parallelogram, and $BF = DE$ by @thm:pgm-properties. In the triangle $CAB$ the line $EF$ is parallel to the side $AB$, so @thm:smr-intercept, with $C$ as the common vertex, gives $CE / CA = CF / CB$. Subtract both sides from 1: $(CA - CE)/CA = (CB - CF)/CB$, that is, $AE / AC = BF / BC$. Now $AE / AC = AD / AB$ by @thm:smr-intercept, and $BF = DE$, so $DE / BC = AD / AB$.
:::

::: figure fig:smr-third-ratio {fig=s16-smr-third-ratio width=0.49}
The line $EF$ is parallel to $AB$. Then $BDEF$ is a parallelogram, and $BF = DE$.
:::

::: example ex:smr-intercept-lengths
In @fig:smr-intercept (a), let $AD = 4$ cm, $DB = 6$ cm, $AE = 5$ cm and $BC = 15$ cm. By @thm:smr-intercept, $AE / EC = AD / DB = 4/6$, so $EC = 5 \cdot 6 / 4 = 7.5$ cm. By @cor:smr-intercept-third, $DE / 15 = AD / AB = 4 / 10$, so $DE = 6$ cm.
:::

::: example ex:smr-intercept-equation
In a triangle $ABC$ with $DE$ parallel to $BC$, the pieces are $AD = x$, $DB = 3$, $AE = x + 2$ and $EC = 5$, in centimetres. Then $x / 3 = (x + 2)/5$, so $5x = 3x + 6$ and $x = 3$. Check: $AD : DB = 3 : 3$ and $AE : EC = 5 : 5$, both $1 : 1$. In fact $D$ and $E$ are midpoints, and $DE$ is the midsegment of Chapter 5.
:::

::: pitfall pit:smr-wrong-ratio (The wrong ratio for the third side)
With $AD = 4$, $DB = 6$ and $BC = 15$, a common error is $DE / BC = AD / DB$, which gives $DE = 10$. The third side goes with the whole side: $DE / BC = AD / AB = 4 / 10$, so $DE = 6$. The pieces $AD$ and $DB$ give a ratio only with the pieces $AE$ and $EC$. A quick test: $DE$ must be shorter than $BC$, because the small triangle sits inside the large one.
:::

The theorem also holds when the parallel cuts the lines $AB$ and $AC$ beyond $B$ and $C$. Then $BC$ is the parallel to the side $DE$ of the triangle $ADE$, and we apply the theorem to that triangle. @exr:smr-x-shape treats the case of a parallel on the other side of $A$.

::: check chk:smr-intercept
1. In a triangle $ABC$, $DE$ is parallel to $BC$ with $D$ on $AB$ and $E$ on $AC$. If $AD = 2$, $AB = 8$ and $AC = 12$, find $AE$ and $EC$.
2. In the same triangle, if $BC = 10$, find $DE$.
3. Which step of the proof of @thm:smr-intercept uses that $DE$ is parallel to $BC$?
4. Why does cutting $AB$ into equal pieces not prove the theorem when $AD : DB = \sqrt{2} : 1$?
:::
