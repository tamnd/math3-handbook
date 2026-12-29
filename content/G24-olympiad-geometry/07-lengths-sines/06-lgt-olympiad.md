---
title: Olympiad problems
---

Two problems show the two uses of the chapter. In the first, Ptolemy's theorem gives a length that no angle chase gives. In the second, Ceva's theorem in sines turns a question on angles into an inequality between products of sines.

## Two equal areas

::: example ex:lgt-imo2007 (IMO 2007, Problem 4)
In the triangle $ABC$ the bisector of the angle $BCA$ meets the circumcircle again at $R$. It meets the perpendicular bisector of $BC$ at $P$, and the perpendicular bisector of $AC$ at $Q$. The midpoint of $BC$ is $K$ and the midpoint of $AC$ is $L$. Prove that the triangles $RPK$ and $RQL$ have the same area [@imo2007].
:::

@fig:lgt-imo2007 shows the two shaded triangles.

::: figure fig:lgt-imo2007 {fig=g24-lgt-imo2007 width=0.6}
IMO 2007, Problem 4. The bisector from $C$ meets the perpendicular bisectors of $BC$ and $AC$ at $P$ and $Q$, and the circumcircle at $R$. The triangles $RPK$ and $RQL$ are shaded.
:::

*How the figure leads to the idea.* In @fig:lgt-imo2007 the right triangles $CKP$ and $CLQ$ have the same angle $\gamma = \tfrac12 \angle C$ at $C$. So all their sides are $a$ or $b$ times a function of $\gamma$. The lengths $\lvert PR \rvert$ and $\lvert QR \rvert$ need $\lvert CR \rvert$, and $CR$ is a diagonal of the quadrilateral $ACBR$ in the circle.

::: proof
Let $\gamma = \tfrac12 \angle C$, so $0^\circ < \gamma < 90^\circ$. The ray of the bisector from $C$ makes the angle $\gamma$ with $CB$. It meets the line through $K$ perpendicular to $CB$ at $P$, with $\lvert CP \rvert = a/(2\cos\gamma)$ and $\lvert PK \rvert = \tfrac12 a \tan\gamma$. In the same way $\lvert CQ \rvert = b/(2\cos\gamma)$ and $\lvert QL \rvert = \tfrac12 b \tan\gamma$.

The angles $RCA$ and $RCB$ are both $\gamma$, so by @thm:law-sines-circle in the triangles $RCA$ and $RCB$, $\lvert RA \rvert = \lvert RB \rvert = 2R_0 \sin\gamma$, where $R_0$ is the circumradius. Also $c = 2R_0 \sin 2\gamma = 4R_0 \sin\gamma \cos\gamma$, so $\lvert RA \rvert = c/(2\cos\gamma)$. The bisector meets the side $AB$ at a point $D$ inside the circle, so $D$ is between $C$ and $R$, and $C$ and $R$ lie on opposite sides of $AB$. So $A$ and $B$ separate $C$ and $R$, and @thm:lgt-ptolemy gives
$$ \lvert AC \rvert \cdot \lvert BR \rvert + \lvert CB \rvert \cdot \lvert RA \rvert = \lvert AB \rvert \cdot \lvert CR \rvert , \qquad \text{so} \qquad \lvert CR \rvert = \frac{a + b}{2\cos\gamma} . $$
As $\lvert CP \rvert < \lvert CR \rvert$, the point $P$ is between $C$ and $R$, and $\lvert PR \rvert = b/(2\cos\gamma)$. In the same way $\lvert QR \rvert = a/(2\cos\gamma)$.

The angle $KPC$ is $90^\circ - \gamma$, so $\angle KPR = 90^\circ + \gamma$ and $\sin \angle KPR = \cos\gamma$. By @prop:law-area,
$$ \text{area}(RPK) = \tfrac12 \cdot \frac{b}{2\cos\gamma} \cdot \tfrac12 a \tan\gamma \cdot \cos\gamma = \tfrac18 ab \tan\gamma . $$
The same computation with $a$ and $b$ exchanged gives $\text{area}(RQL) = \tfrac18 ab \tan\gamma$.
:::

No step divides by $a - b$. If $a = b$, then $P = Q$, and the two triangles are mirror images in the bisector.

## An angle of at most thirty degrees

::: example ex:lgt-imo1991 (IMO 1991, Problem 5)
Let $P$ be a point inside the triangle $ABC$. Prove that at least one of the angles $PAB$, $PBC$, $PCA$ is at most $30^\circ$ [@imo1991].
:::

*How the figure leads to the idea.* If all three angles were more than $30^\circ$, their sines would be more than $\tfrac12$, as long as no angle reaches $150^\circ$. Ceva's theorem in sines connects the three angles with the three other angles at the vertices. So we bound a product of sines.

::: proof
Write $\alpha = \angle PAB$, $\beta = \angle PBC$, $\gamma = \angle PCA$, and $\alpha' = \angle PAC$, $\beta' = \angle PBA$, $\gamma' = \angle PCB$. By @thm:lgt-sine-ceva, $\sin\alpha \sin\beta \sin\gamma = \sin\alpha' \sin\beta' \sin\gamma'$. By @eq:lgt-product and @thm:dha-double, with $\alpha + \alpha' = A$,
$$ 2 \sin\alpha \sin\alpha' = \cos(\alpha - \alpha') - \cos A \le 1 - \cos A = 2 \sin^2 \tfrac12 A . $$
With the same bounds at $B$ and $C$, and as all the sines are positive,
$$ (\sin\alpha \sin\beta \sin\gamma)^2 = (\sin\alpha \sin\alpha')(\sin\beta \sin\beta')(\sin\gamma \sin\gamma') \le \bigl( \sin\tfrac12 A \, \sin\tfrac12 B \, \sin\tfrac12 C \bigr)^2 . $$
Put $x = \tfrac12 A$, $y = \tfrac12 B$, $z = \tfrac12 C$, so $x + y + z = 90^\circ$ and $\cos(x + y) = \sin z$. Then $2 \sin x \sin y = \cos(x - y) - \sin z \le 1 - \sin z$, and
$$ \sin x \sin y \sin z \le \tfrac12 (1 - \sin z) \sin z \le \tfrac18 , $$
since $t(1 - t) \le \tfrac14$ for every $t$. So $\sin\alpha \sin\beta \sin\gamma \le \tfrac18$, and one of the three sines is at most $\tfrac12$. Let it be $\sin\alpha$. Then $\alpha \le 30^\circ$ or $\alpha \ge 150^\circ$. In the second case $A > 150^\circ$, so $B < 30^\circ$ and $\beta < B < 30^\circ$. The cases of $\beta$ and $\gamma$ are the same.
:::

The angle $150^\circ$ has the sine $\tfrac12$, so the bound on the sines does not finish the proof by itself. For the centre of an equilateral triangle all three angles are $30^\circ$, so the bound $30^\circ$ cannot be smaller.

::: check chk:lgt-olympiad
1. In @ex:lgt-imo2007, find the two areas for the equilateral triangle with the side $2$.
2. Where does the proof of @ex:lgt-imo1991 use that $P$ is inside the triangle?
:::
