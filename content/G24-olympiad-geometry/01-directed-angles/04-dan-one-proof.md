---
title: One proof for every picture
---

We return to the opening problem. Its two pictures needed two school proofs, and a tangent line instead of the line through $A$ would need a third. With @thm:dan-concyclic and @prop:dan-tangent one chain of equations covers all of them.

::: theorem thm:dan-reim (Reim's theorem) {lean="none: G24 writes no Lean; the proof is a chain of the directed circle theorems of this chapter"}
Let the circles $\Gamma_1$ and $\Gamma_2$ meet at two points $A$ and $B$. Let $a \ne AB$ be a line through $A$, and let $C$ and $D$ be its second points on $\Gamma_1$ and $\Gamma_2$. Here $C = A$ when $a$ touches $\Gamma_1$, and $D = A$ when $a$ touches $\Gamma_2$. Define $E$ and $F$ in the same way for a line $b \ne AB$ through $B$.

(a) If $C \ne E$ and $D \ne F$, then the lines $CE$ and $DF$ are parallel or equal.

(b) Conversely, let $C$ and $E$ be points of $\Gamma_1$ other than $A$ and $B$, with $C \ne E$. Let $D$ be a point of the line $CA$ and $F$ a point of the line $EB$, such that no three of $A$, $B$, $D$, $F$ lie on a line. If $DF$ is parallel to $CE$, then $A$, $B$, $D$ and $F$ are concyclic.
:::

::: proof
(a) We prove that $\measuredangle(CE, a) \equiv \measuredangle(b, AB)$. The same claim for $\Gamma_2$ gives $\measuredangle(DF, a) \equiv \measuredangle(b, AB)$, so $\measuredangle(CE, DF) \equiv 0$ by laws (i) and (ii), and law (iii) ends the proof. The point $C$ is not $B$, because $a \ne AB$, and in the same way $E \ne A$.

*Case $C \ne A$ and $E \ne B$.* The points $A$, $B$, $C$, $E$ are four different points of $\Gamma_1$, so by @thm:dan-concyclic, with the chord $EA$,
$$ \measuredangle(CE, a) = \measuredangle ECA \equiv \measuredangle EBA = \measuredangle(b, AB) . $$

*Case $C = A$ and $E \ne B$.* The line $a$ touches $\Gamma_1$ at $A$, so $\measuredangle(a, AE) \equiv \measuredangle ABE$ by @prop:dan-tangent. By law (i), $\measuredangle(CE, a) = \measuredangle(AE, a) \equiv \measuredangle EBA = \measuredangle(b, AB)$.

*Case $C \ne A$ and $E = B$.* The line $b$ touches $\Gamma_1$ at $B$, so $\measuredangle(b, BA) \equiv \measuredangle BCA = \measuredangle(CE, a)$ by @prop:dan-tangent.

*Case $C = A$ and $E = B$.* Take a third point $Y$ of $\Gamma_1$. By @prop:dan-tangent, $\measuredangle(a, AB) \equiv \measuredangle AYB$ and $\measuredangle(b, BA) \equiv \measuredangle BYA$. So $\measuredangle(CE, a) = \measuredangle(AB, a) \equiv -\measuredangle AYB = \measuredangle BYA \equiv \measuredangle(b, AB)$.

(b) The line $DA$ is the line $CA$, and $BF$ is the line $BE$. As $DF \parallel CE$, laws (ii) and (iii) and @thm:dan-concyclic on $\Gamma_1$ give
$$ \measuredangle FDA = \measuredangle(DF, CA) \equiv \measuredangle(CE, CA) = \measuredangle ECA \equiv \measuredangle EBA = \measuredangle FBA . $$
The points $D$ and $B$ are not on the line $FA$, so $A$, $B$, $D$, $F$ are concyclic by @thm:dan-concyclic.
:::

Part (a) with $a$ and $b$ not tangent is the opening problem, for both pictures of @fig:dan-opening at once. The proof did not ask where $A$ lies on the segment $CD$. In this case the lines are not equal. We have $C \ne D$, since a common point of the circles other than $A$ is $B$, which is not on $a$. If $CE$ and $DF$ were one line, it would contain $C$ and $D$, so it would be $a$. But $a$ meets $\Gamma_1$ only at $A$ and $C$, not at $E$. @fig:dan-reim-tangent shows the case $C = A$; there the line $CE$ is the line $AE$.

::: figure fig:dan-reim-tangent {fig=g24-dan-reim-tangent width=0.85}
Reim's theorem with a tangent. The line $a$ touches $\Gamma_1$ at $A$ and meets $\Gamma_2$ again at $D$. A line through $B$ meets the circles again at $E$ and $F$. The lines $AE$ and $DF$ are parallel.
:::

## An olympiad problem

The next problem is Problem 4 of the International Mathematical Olympiad of 2015 [@imo2015]. We restate it.

::: example ex:dan-imo2015 (IMO 2015, Problem 4)
The triangle $ABC$ has the circumcircle $\Omega$ with centre $O$. A circle $\Gamma$ with centre $A$ meets the segment $BC$ at $D$ and $E$, where $B$, $D$, $E$, $C$ are different and lie on $BC$ in this order. The circles $\Gamma$ and $\Omega$ meet at $F$ and $G$, where $A$, $F$, $B$, $C$, $G$ lie on $\Omega$ in this order. The circle through $B$, $D$, $F$ meets the segment $AB$ again at $K$, and the circle through $C$, $G$, $E$ meets the segment $CA$ again at $L$. The lines $FK$ and $GL$ are different and meet at $X$. Prove that $X$ lies on the line $AO$.
:::

Look at @fig:dan-imo2015. The figure is symmetric in a loose way: $F$ and $G$ are mirror images in $AO$, because both $A$ and $O$ are equally far from them. So we try to show that the reflection in $AO$ maps the line $FK$ onto the line $GL$. By @prop:dan-reflection it is enough to show $\measuredangle(FK, FG) \equiv \measuredangle(GF, GL)$, and each side is a short walk through the circles $BDFK$, $\Gamma$ and $CGEL$.

::: figure fig:dan-imo2015 {fig=g24-dan-imo2015 width=0.85}
IMO 2015, Problem 4. The circle $\Gamma$ with centre $A$ meets $BC$ at $D$ and $E$ and the circumcircle at $F$ and $G$. The circles $BDF$ and $CGE$ give $K$ and $L$, and the lines $FK$ and $GL$ meet at $X$ on the line $AO$.
:::

::: proof
*Different points.* The line $BC$ meets $\Gamma$ only at $D$ and $E$, and $\Omega$ only at $B$ and $C$ (@cor:cir-line-twice). So $D$ and $E$ are not on $\Omega$, and $B$ and $C$ are not on $\Gamma$. Hence $D$, $E$, $F$, $G$ are four different points of $\Gamma$. The line $AB$ meets $\Omega$ only at $A$ and $B$, and $F \ne A, B$, so $F$ is not on $AB$, and $F \ne K$. The point $K$ is not $D$, because the lines $AB$ and $BC$ share only $B$. So $B$, $D$, $F$, $K$ are four different points of a circle, and in the same way $C$, $G$, $E$, $L$ are.

*The mirror.* We have $\lvert AF \rvert = \lvert AG \rvert$ and $\lvert OF \rvert = \lvert OG \rvert$, so $A$ and $O$ lie on the perpendicular bisector of $FG$ by @thm:iso-perp-bisector, and this bisector is $AO$. Let $t$ be the tangent to $\Omega$ at $A$. Both $t$ and $FG$ are perpendicular to $AO$ (@thm:cir-tangent-radius (b)), so $\measuredangle(FG, t) \equiv 0$ by laws (ii) and (iv), and @prop:dan-tangent gives
$$ \measuredangle(FG, CA) \equiv \measuredangle(t, AC) \equiv \measuredangle ABC . $$

*The angles at $F$ and $G$.* By @thm:dan-concyclic on the circle $BDFK$, on $\Gamma$ and on the circle $CGEL$,
$$ \measuredangle(FK, FG) \equiv \measuredangle KFD + \measuredangle DFG \equiv \measuredangle KBD + \measuredangle DFG = \measuredangle ABC + \measuredangle DFG , $$
$$ \begin{aligned} \measuredangle(GF, GL) &\equiv \measuredangle FGE + \measuredangle EGL \equiv \measuredangle FDE + \measuredangle ECL \\ &= \measuredangle(DF, BC) + \measuredangle(BC, CA) \equiv \measuredangle(DF, FG) + \measuredangle(FG, CA) . \end{aligned} $$
The last sum is $\measuredangle DFG + \measuredangle ABC$. So $\measuredangle(FK, FG) \equiv \measuredangle(GF, GL)$.

*The reflection.* Let $\sigma$ be the reflection in $AO$. By @def:mov-flip it swaps $F$ and $G$, so it maps the line $FG$ to itself and the line $FK$ to a line $m$ through $G$. By @prop:dan-reflection (b), $\measuredangle(m, GF) \equiv -\measuredangle(FK, FG) \equiv -\measuredangle(GF, GL) = \measuredangle(GL, GF)$. So $\measuredangle(m, GL) \equiv 0$, and $m = GL$ by law (iii), since both pass through $G$. A reflection applied twice is the identity, so $\sigma$ also maps $GL$ to $FK$. Then $\sigma(X)$ lies on both lines, and these lines meet only at $X$. So $\sigma(X) = X$, and $X$ lies on the mirror $AO$.
:::

The proof never used the order of the points on $\Omega$ or the fact that $K$ and $L$ lie on the segments.

::: check chk:dan-one-proof
1. In @thm:dan-reim, the line $a$ touches $\Gamma_2$ at $A$ but not $\Gamma_1$. Which points are $C$ and $D$?
2. In part (b) of @thm:dan-reim, why must no three of $A$, $B$, $D$, $F$ lie on a line?
3. In the proof of @ex:dan-imo2015, where do we use that the lines $FK$ and $GL$ are different?
:::
