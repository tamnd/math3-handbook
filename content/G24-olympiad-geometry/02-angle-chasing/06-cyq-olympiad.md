---
title: An olympiad problem
---

The last problem of the chapter needs the first two habits of @sec:cyq-method.

## Problem 4 of 2022

::: example ex:cyq-imo2022 (IMO 2022, Problem 4)
Let $ABCDE$ be a convex pentagon with $\lvert BC \rvert = \lvert DE \rvert$. A point $T$ inside the pentagon satisfies $\lvert TB \rvert = \lvert TD \rvert$, $\lvert TC \rvert = \lvert TE \rvert$ and $\angle ABT = \angle TEA$. The line $AB$ meets the lines $CD$ and $CT$ at $P$ and $Q$, and the points $P$, $B$, $A$, $Q$ lie on their line in this order. The line $AE$ meets the lines $CD$ and $DT$ at $R$ and $S$, and the points $R$, $E$, $A$, $S$ lie on their line in this order. Prove that $P$, $S$, $Q$, $R$ lie on a circle.
:::

@fig:cyq-imo2022 shows such a pentagon with the points in the given order.

::: figure fig:cyq-imo2022 {fig=g24-cyq-imo2022 width=0.6}
The figure of @ex:cyq-imo2022. The circle through $P$, $S$, $Q$, $R$ is the claim. The dashed circle through $C$, $D$, $Q$, $S$ is the bridge.
:::

This is the fourth problem of the olympiad in Oslo [@imo2022, Problem 4]. The three pairs of equal lengths make the triangles $TBC$ and $TDE$ congruent, so the angles at $T$ are equal. The claim asks for $\measuredangle QPR \equiv \measuredangle QSR$. The angle at $P$ is between the lines $AB$ and $CD$, but the line $CD$ does not pass near $S$. In @fig:cyq-imo2022 the points $C$, $D$, $Q$, $S$ seem to lie on a circle. This circle relates the angles at $Q$ and $S$ to angles with a side on the line $CD$, so we prove it first.

::: proof
*The position of $T$.* The pentagon is convex, so it lies on one side of the line $AB$, and $C$ and $T$ are strictly on that side. So the segment $CT$ does not meet the line $AB$, and $Q$ is not on it. The point $Q$ is on the ray $BA$, so it is on the side of $BC$ where $A$ and $T$ are, and $C$ is not between $T$ and $Q$. Thus $T$ is between $C$ and $Q$. In the same way $T$ is between $D$ and $S$. The point $T$ is not on a side line of the pentagon, so the triangles below are not degenerate.

*Two similar triangles.* By @thm:cgr-sss the triangles $TBC$ and $TDE$ are congruent, so $\angle BTC = \angle DTE$. Since $T$ is between $C$ and $Q$, we get $\angle BTQ = 180^\circ - \angle BTC$, and also $\angle ETS = 180^\circ - \angle DTE$. So $\angle BTQ = \angle ETS$. The point $Q$ is on the ray $BA$ and $S$ is on the ray $EA$, so $\angle TBQ = \angle ABT = \angle TEA = \angle TES$. By @thm:smr-aa the triangles $TBQ$ and $TES$ are similar. Thus $\angle BQT = \angle EST$, and
$$ \frac{\lvert TQ \rvert}{\lvert TS \rvert} = \frac{\lvert TB \rvert}{\lvert TE \rvert} = \frac{\lvert TD \rvert}{\lvert TC \rvert} . $$

*The bridge circle.* The last equation gives $\lvert TQ \rvert / \lvert TD \rvert = \lvert TS \rvert / \lvert TC \rvert$. The angles $\angle QTS$ and $\angle DTC$ are vertical angles, so they are equal. By @thm:smr-sas the triangles $TQS$ and $TDC$ are similar, and $\angle TQS = \angle TDC$.

*The senses.* We use @lem:dan-orientation. The points $C$ and $Q$ are on opposite sides of the line $TB$, so $T$, $B$, $Q$ and $T$, $B$, $C$ run in opposite senses. In the same way $T$, $E$, $S$ and $T$, $E$, $D$ run in opposite senses. The point $T$ and the remaining vertices are on one side of each side line. So $B$, $C$, $T$ runs as $B$, $C$, $D$, which runs as $C$, $D$, $E$, which runs as $D$, $E$, $T$. So $T$, $B$, $C$ runs as $T$, $D$, $E$, and opposite to $T$, $E$, $D$. Together, $T$, $B$, $Q$ and $T$, $E$, $S$ run in opposite senses. Also, $T$, $Q$, $S$ runs opposite to $T$, $C$, $S$, which runs opposite to $T$, $C$, $D$. So $T$, $Q$, $S$ runs as $T$, $C$, $D$, and opposite to $T$, $D$, $C$.

*The chase.* By @lem:cyq-sense, the equal ordinary angles give
$$ \begin{aligned} \measuredangle(AB, CT) &= \measuredangle BQT \equiv -\measuredangle EST = \measuredangle(DT, AE) , \\ \measuredangle(CT, QS) &= \measuredangle TQS \equiv -\measuredangle TDC = \measuredangle(CD, DT) . \end{aligned} $$
(The second equation says that $C$, $D$, $Q$, $S$ lie on a circle, by @thm:dan-concyclic.) The point $Q$ is on the line $AB$ and $R$ is on the line $CD$. The addition law splits the angle at $P$ into four terms, and we replace the first two terms by the right sides of the two equations. Then the terms $\measuredangle(CD, DT)$ and $\measuredangle(DT, CD)$ cancel, and the addition law joins the other two terms:
$$ \begin{aligned} \measuredangle QPR = \measuredangle(AB, CD) &\equiv \measuredangle(AB, CT) + \measuredangle(CT, QS) + \measuredangle(QS, DT) + \measuredangle(DT, CD) \\ &\equiv \measuredangle(DT, AE) + \measuredangle(CD, DT) + \measuredangle(QS, DT) + \measuredangle(DT, CD) \\ &\equiv \measuredangle(QS, AE) = \measuredangle QSR . \end{aligned} $$
The points $P$ and $S$ are not on the line $QR$. Indeed, if this line contains $P$, then it is the line $AB$, and $R = A$, which the given order of the points excludes. If it contains $S$, then it is the line $AE$, and $Q = A$, which the given order of the points excludes. By @thm:dan-concyclic, $P$, $S$, $Q$, $R$ lie on a circle.
:::

::: check chk:cyq-olympiad
1. Where did the proof use that the pentagon is convex?
2. Prove that $\lvert TQ \rvert \cdot \lvert TC \rvert = \lvert TS \rvert \cdot \lvert TD \rvert$.
3. Find the centre of the rotation that maps $B$ to $D$ and $C$ to $E$.
:::
