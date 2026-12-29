---
title: The incentre
---

The orthocentre of a triangle on the unit circle is $a + b + c$. The incentre is harder. A formula for it has to tell the incentre from the three excentres, which lie on the same bisectors. The halves of the arcs make this choice, and the half of an argument belongs to a square root. So we take square roots of $a$, $b$, $c$.

Let $B \ne C$ be points of the unit circle $\Gamma$, and let $A$ be a third point of it. As in @thm:cyq-arc-midpoint, let $L$ be the point of $\Gamma$ on the perpendicular bisector of $BC$, on the other side of $BC$ from $A$. We call $L$ the *midpoint of the arc $BC$ away from $A$*. The perpendicular bisector passes through the centre, so it meets $\Gamma$ at $L$ and at the opposite point $-l$. This second point is the midpoint of the arc $BC$ that contains $A$.

## The right square roots

::: lemma lem:cxg-square-roots (The right square roots) {lean="none: G24 writes no Lean"}
Let $A$, $B$, $C$ be three different points of the unit circle. There are numbers $u$, $v$, $w$ with $u^2 = a$, $v^2 = b$, $w^2 = c$ such that $-vw$, $-wu$, $-uv$ are the midpoints of the arcs $BC$, $CA$, $AB$ away from $A$, $B$, $C$. Exactly two triples have this property, $(u, v, w)$ and $(-u, -v, -w)$.
:::

::: proof
*A claim.* Let $\theta_1 < \theta_2 < \theta_3 < \theta_1 + 360^\circ$. Then the midpoint of the arc from $e^{i\theta_1}$ to $e^{i\theta_2}$ away from $e^{i\theta_3}$ is $m = e^{i(\theta_1 + \theta_2)/2}$. To see this, multiply each point by $\overline{m}$. This is a rotation about 0, so it keeps the circle, the lines, the perpendicular bisectors and the sides of lines. Put $\delta = \tfrac12(\theta_2 - \theta_1)$, so $0^\circ < \delta < 180^\circ$. The two ends become $e^{-i\delta}$ and $e^{i\delta}$, and $m$ becomes $1$. The chord is the line $x = \cos\delta$, and its perpendicular bisector is the real axis, which meets the circle at $1$ and $-1$. The third point becomes $e^{i\varphi}$ with $\varphi = \theta_3 - \tfrac12(\theta_1 + \theta_2)$, so $\delta < \varphi < 360^\circ - \delta$ and $\cos\varphi < \cos\delta < 1$. So $1$ and the third point are on different sides of the chord, and this proves the claim.

*The choice.* If we exchange two of the pairs $(a, u)$, $(b, v)$, $(c, w)$, the three conditions only change places. So we may name the points so that $a = e^{2i\alpha}$, $b = e^{2i\beta}$, $c = e^{2i\gamma}$ with $0^\circ \le \alpha < \beta < \gamma < 180^\circ$. This covers both senses of the triangle $ABC$. Put
$$ u = e^{i\alpha}, \qquad v = -e^{i\beta}, \qquad w = e^{i\gamma} . $$
Then $u^2 = a$, $v^2 = b$, $w^2 = c$. We apply the claim three times:

- to $2\alpha < 2\beta < 2\gamma$: the midpoint of the arc $AB$ away from $C$ is $e^{i(\alpha + \beta)} = -uv$;
- to $2\beta < 2\gamma < 2\alpha + 360^\circ$: the midpoint of the arc $BC$ away from $A$ is $e^{i(\beta + \gamma)} = -vw$;
- to $2\gamma < 2\alpha + 360^\circ < 2\beta + 360^\circ$: the midpoint of the arc $CA$ away from $B$ is $e^{i(\gamma + \alpha + 180^\circ)} = -wu$.

*Only two triples.* By @thm:uni-nth-roots, $a$ has the two square roots $\pm u$, and in the same way for $b$ and $c$. Each triple is $(\varepsilon_1 u, \varepsilon_2 v, \varepsilon_3 w)$ with signs $\varepsilon_j = \pm 1$. Its products are $-\varepsilon_2\varepsilon_3 vw$, $-\varepsilon_3\varepsilon_1 wu$, $-\varepsilon_1\varepsilon_2 uv$. A midpoint $l$ is not $-l$, so the triple has the property exactly when $\varepsilon_2\varepsilon_3 = \varepsilon_3\varepsilon_1 = \varepsilon_1\varepsilon_2 = 1$, that is when $\varepsilon_1 = \varepsilon_2 = \varepsilon_3$.
:::

The proof shows what a wrong choice does. If only $u$ changes its sign, then $-vw$ stays, but $-wu$ and $-uv$ become the midpoints of the arcs $CA$ and $AB$ that contain $B$ and $C$. Six of the eight triples are wrong in this way.

## The formula

::: theorem thm:cxg-incentre (The incentre on the unit circle) {lean="none: G24 writes no Lean; Mathlib has the incentre in Mathlib/Geometry/Euclidean/Incenter/Basic.lean, not this formula"}
Let $ABC$ be a triangle on the unit circle, and choose $u$, $v$, $w$ as in @lem:cxg-square-roots. Then the incentre $I$ is the point
$$ -(uv + vw + wu) . $$
:::

Here the small letter of $I$ would clash with the imaginary unit, so we write the point itself.

::: proof
Let $L$, $M$, $K$ be the midpoints of the arcs $BC$, $CA$, $AB$ away from $A$, $B$, $C$, so $l = -vw$, $m = -wu$, $k = -uv$. By @thm:cyq-arc-midpoint, $L$ is on the bisector of the angle at $A$, and $L \ne A$. So the bisector is the line $AL$. We test $j = -(uv + vw + wu)$ with @prop:cxg-chord (a) for this line. Here $al = -u^2vw$ and $\overline{j} = -\bigl(\frac{1}{uv} + \frac{1}{vw} + \frac{1}{wu}\bigr) = -\frac{u + v + w}{uvw}$. So
$$ j + al\,\overline{j} = -(uv + vw + wu) + u(u + v + w) = u^2 - vw = a + l . $$
Thus $J$ is on the bisector $AL$. The same computation, with the letters moved round, puts $J$ on the bisectors $BM$ and $CK$. The bisectors from $A$ and $B$ are different lines, since $B$ is not on the bisector from $A$. They meet only at $I$, so $J = I$.
:::

The formula has a second reading. The points $K$, $L$, $M$ are on the unit circle, and $-(uv + vw + wu) = k + l + m$. So by @prop:cxg-orthocentre, the incentre is the orthocentre of the triangle $KLM$ of the arc midpoints (@fig:cxg-arcs).

::: figure fig:cxg-arcs {fig=g24-cxg-arcs width=0.55}
The midpoints $K$, $L$, $M$ of the arcs $AB$, $BC$, $CA$ away from the third vertex. The bisectors $AL$, $BM$, $CK$ meet at $I = -(uv + vw + wu)$, and they are the altitudes of the dashed triangle $KLM$.
:::

*A test with numbers.* Take $a = 1$, $b = i$, $c = -1$. The angle at $B$ is right, because $AC$ is a diameter. The halves of the arguments are $0^\circ$, $45^\circ$, $90^\circ$, so the proof gives $u = 1$, $v = -e^{i45^\circ}$, $w = i$. Then $-uv = e^{i45^\circ}$ and $-vw = e^{i135^\circ}$ are the midpoints of the arcs $AB$ and $BC$, and $-wu = -i$ is the midpoint of the lower arc $CA$. The formula gives the point
$$ -(uv + vw + wu) = e^{i45^\circ}(1 + i) - i = \sqrt2\,i - i = (\sqrt2 - 1)\,i . $$
By symmetry $I$ is on the imaginary axis. The legs are $\sqrt2$ and the hypotenuse is $2$, so the inradius is $\tfrac12(\sqrt2 + \sqrt2 - 2) = \sqrt2 - 1$, and the two answers agree.

::: check chk:cxg-incentre
1. With $a = 1$, $b = i$, $c = -1$, take the wrong triple $u = 1$, $v = e^{i45^\circ}$, $w = i$. Compute $-(uv + vw + wu)$. Which point of the figure is it?
2. Of the eight triples $(\pm u, \pm v, \pm w)$, how many are right? Why do the right ones give the same incentre?
:::
