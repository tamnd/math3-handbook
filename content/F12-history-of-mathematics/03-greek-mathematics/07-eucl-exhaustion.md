---
title: Exhaustion
---

Book XII of the Elements compares curved figures, and its first tool comes from Book X. Elements X.1 lets a geometer make a remainder smaller than any given magnitude, without ever reaching zero. With it, XII.2 proves that circles are to one another as the squares on their diameters. The method of the proof is the subject of this section.

## Elements X.1

In Heath's translation, X.1 reads [@heath1908, vol. III, p. 14]:

> Two unequal magnitudes being set out, if from the greater there be subtracted a magnitude greater than its half, and from that which is left a magnitude greater than its half, and if this process be repeated continually, there will be left some magnitude which will be less than the lesser magnitude set out.

Taking away more than half leaves less than half. So the remainders $a_0, a_1, a_2, \ldots$ satisfy $2a_{k+1} < a_k$. Euclid's proof takes a multiple of the lesser magnitude that exceeds the greater one. This is Definition 4 of Book V, the axiom of Archimedes of G2.

::: lemma lem:eucl-x1 (Elements X.1) {lean="none: for real numbers this is a short consequence of exists_nat_gt in Mathlib, and magnitudes are no Mathlib structure"}
Let $e$ and $a_0, a_1, a_2, \ldots$ be magnitudes of one kind that satisfy the axiom of Archimedes, with $2a_{k+1} < a_k$ for every $k$. Then $a_n < e$ for some $n$.
:::

::: proof
From $2a_{k+1} < a_k$ we get $2^{k+1} a_{k+1} < 2^k a_k$ for every $k$. By induction, $2^n a_n \le a_0$ for every $n$. By the axiom of Archimedes there is a whole number $n \ge 1$ with $ne > a_0$. Since $2^n > n$, we get
$$ 2^n e > ne > a_0 \ge 2^n a_n. $$
So $2^n e > 2^n a_n$, and therefore $e > a_n$.
:::

After the proof, the text of X.1 adds that the theorem can be proved in the same way if halves are taken away (p. 15). @exr:eucl-halves asks you to check this.

## Circles and the squares on their diameters

Elements XII.2 states: "Circles are to one another as the squares on the diameters" [@heath1908, vol. III, p. 371]. Its proof uses a lemma, XII.1: similar polygons inscribed in circles are to one another as the squares on the diameters. We state both in modern form. For a circle of radius $r$ let $C(r)$ be its area, and let $P_k(r)$ be the area of the regular inscribed polygon with $2^{k+1}$ sides. So $P_1(r)$ belongs to the square, $P_2(r)$ to the octagon, and so on. The proof uses three facts about these areas.

1. A polygon inscribed in a circle has a smaller area than the circle, so $P_k(r) < C(r)$.
2. The regular polygons with the same number of sides are similar, and $P_k(r) = r^2 P_k(1)$. This is XII.1.
3. The inscribed square is more than half of the circle, and each doubling of the sides removes more than half of what is left. So $C(r) - P_1(r) < C(r)/2$ and $C(r) - P_{k+1}(r) < (C(r) - P_k(r))/2$.

Euclid proves the third fact on the figure (pp. 371-372). The inscribed square is half of the circumscribed square, and the circumscribed square is greater than the circle. For a doubling, take a side $AB$ of the polygon and the midpoint $M$ of its arc. The triangle $AMB$ is half of the rectangle on $AB$ whose opposite side touches the circle at $M$. That rectangle contains the segment on $AB$, so the triangle is more than half of the segment. The new polygon adds all these triangles. @fig:eucl-exhaustion shows the first three polygons.

::: figure fig:eucl-exhaustion {fig=f12-eucl-exhaustion width=0.9}
The inscribed square, octagon and 16-gon of a circle with radius 1. The parts of the circle outside each polygon stay white. Each doubling of the sides removes more than half of them.
:::

::: theorem thm:eucl-xii2 (Elements XII.2) {lean="none: the statement is about ratios of areas in Euclid's sense, and the modern disc area is Complex.volume_ball in Mathlib"}
Let $C$ and $P_k$ satisfy the three facts above. Then for any radii $r, s > 0$,
$$ \frac{C(r)}{C(s)} = \frac{r^2}{s^2}. $$ {#eq:eucl-xii2}
:::

::: proof
By fact 3 and @lem:eucl-x1, for each $r$ and each $e > 0$ there is a $k$ with $C(r) - P_k(r) < e$. Put $q = r^2/s^2$, so that $P_k(r) = q P_k(s)$ for every $k$ by fact 2.

Suppose that $C(r) < q\, C(s)$, and put $S = C(r)/q$, so $S < C(s)$. Choose $k$ with $C(s) - P_k(s) < C(s) - S$. Then $P_k(s) > S$, and so $P_k(r) = q P_k(s) > qS = C(r)$. This contradicts fact 1.

Suppose that $C(r) > q\, C(s)$. Then $C(s) < C(r)/q = (s^2/r^2)\, C(r)$. This is the first case with $r$ and $s$ exchanged, so it is also impossible. So $C(r) = q\, C(s)$, which is @eq:eucl-xii2.
:::

Heath calls this pattern of proof the **method of exhaustion**, and he names it as the main feature of Book XII [@heath1908, vol. III, p. 365]. The inscribed polygons exhaust the circle: X.1 makes the part left over less than any given area, and two contradictions exclude "less" and "greater". Heath adds that the discovery of the method is attributed to Eudoxus, mainly on the evidence of Archimedes.

Euclid's proof has the same two cases. In the first he assumes an area $S$ with the square on one diameter to the square on the other as the first circle to $S$. Heath points out that this assumes a fourth proportional to three areas. He reports Simson's view that it is enough that such an area can exist, though no construction gives it. Euclid then reduces the second case to the first, as we did (p. 375).

::: example ex:eucl-polygons (The polygons for radius 1)
The regular polygon with $n$ sides in a circle of radius 1 has the area $(n/2) \sin(2\pi/n)$. So $P_1(1) = 2$, $P_2(1) = 2\sqrt 2 \approx 2.828427$ and $P_3(1) = 4\sqrt{2 - \sqrt 2} \approx 3.061467$. With the modern value $C(1) = \pi \approx 3.141593$, the parts left over are about $1.141593$, $0.313166$ and $0.080125$. Each is less than half of the one before. The program in examples/F12/anthyphairesis computes these areas and checks the rule of more than half.
:::

## What the restatement loses

The theorem compares two real numbers $C(r)/C(s)$ and $r^2/s^2$. XII.2 compares two ratios in the sense of Book V, a ratio of circles and a ratio of squares. Euclid never gives a circle an area as a number, and he never names the constant $\pi$. The facts 1 to 3 are statements about areas that Euclid takes from the figure. A modern proof must first define the area of a disc, for example by integrals, and then prove the three facts.

The proof gives a method, not a value. It shows that the circle is to the square on its diameter always in one ratio, but it does not say what that ratio is. Chapter 4 follows Archimedes, who used the same method with inscribed and circumscribed polygons to bound this ratio.

::: check chk:eucl-exhaustion

1. In @lem:eucl-x1, take $a_0 = 1$, $a_{k+1} = a_k/3$ and $e = 1/100$. Find the least $n$ with $a_n < e$, and the $n$ that the proof gives.
2. Why does fact 2 hold for the square, with $P_1(r) = 2r^2$?
3. In the proof of @thm:eucl-xii2, where is fact 1 used?
:::
