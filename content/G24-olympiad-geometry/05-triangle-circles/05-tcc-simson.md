---
title: The pedal triangle and the Simson line
---

Drop the perpendiculars from a point $P$ to the three side lines. Their feet form a triangle, and its sides measure how far $P$ is from the vertices. For one family of points the triangle is flat: the three feet lie on one line. Olympiad problems use this line often, and its proof is a model of a directed angle chase with all its cases.

## The pedal triangle

::: definition def:tcc-pedal (Pedal triangle) {lean="none: G24 writes no Lean; the pedal triangle is the triangle of three feet"}
Let $P$ be a point, and let $P_a$, $P_b$, $P_c$ be the feet of the perpendiculars from $P$ to the lines $BC$, $CA$, $AB$. If the three feet are not collinear, the triangle $P_a P_b P_c$ is the **pedal triangle** of $P$. If they are collinear, we say that the pedal triangle of $P$ is *flat*.
:::

A point $P$ of a side line is its own foot on that line. For $P = A$ we get $P_b = P_c = A$, and two feet coincide.

::: proposition prop:tcc-pedal-sides (The sides of the pedal triangle) {lean="none: G24 writes no Lean; the proof is a computation with coordinates"}
For every point $P$,
$$ \lvert P_b P_c \rvert = \lvert PA \rvert \sin A , \qquad \lvert P_c P_a \rvert = \lvert PB \rvert \sin B , \qquad \lvert P_a P_b \rvert = \lvert PC \rvert \sin C . $$
By @thm:law-sines-circle, also $\lvert P_b P_c \rvert = a \lvert PA \rvert / (2R)$, and in the same way for the other two.
:::

::: proof
Take $A$ as the origin, $B$ on the positive $x$-axis and $C$ above it. Then the unit vectors $\mathbf{u} = (1, 0)$ and $\mathbf{v} = (\cos A, \sin A)$ point along $AB$ and $AC$. Let $P = (x, y)$, and write $c = \cos A$ and $s = \sin A$ here. By @thm:dot-projection, the feet are $P_c = x \mathbf{u}$ and $P_b = t \mathbf{v}$ with $t = xc + ys$. Then
$$ \lvert P_b P_c \rvert^2 = t^2 - 2xtc + x^2 = x^2 c^2 + 2xycs + y^2 s^2 - 2x^2 c^2 - 2xycs + x^2 = s^2 (x^2 + y^2) . $$
So $\lvert P_b P_c \rvert = \lvert PA \rvert \sin A$. The computation uses no case of the figure, so it holds for every $P$, also for $P = A$ and for $P$ on a side line. The other two sides follow in the same way.
:::

@fig:tcc-pedal shows a second view of the proof. The feet $P_b$ and $P_c$ lie on the circle with the diameter $PA$, by @cor:cir-semicircle (b). So $P_b P_c$ is a chord of a circle with the diameter $\lvert PA \rvert$.

::: figure fig:tcc-pedal {fig=g24-tcc-pedal width=0.5}
The pedal triangle $P_a P_b P_c$ of a point $P$ inside the triangle. The dashed circle with the diameter $PA$ passes through $P_b$ and $P_c$.
:::

::: example ex:tcc-ptolemy (An inequality of Ptolemy)
Prove that $a \lvert PA \rvert \le b \lvert PB \rvert + c \lvert PC \rvert$ for every point $P$.
:::

*How the figure leads to the idea.* In @fig:tcc-pedal the three sides of the pedal triangle are the three products, divided by $2R$. Three lengths between three points obey the triangle inequality.

::: proof
For any three points, $\lvert P_b P_c \rvert \le \lvert P_b P_a \rvert + \lvert P_a P_c \rvert$, with equality when $P_a$ is between $P_b$ and $P_c$. Multiply by $2R$ and use @prop:tcc-pedal-sides.
:::

## The Simson line

::: theorem thm:tcc-simson (The feet are collinear on the circumcircle) {lean="none: G24 writes no Lean; the proof is a directed angle chase"}
Let $\Gamma$ be the circumcircle of $ABC$. For every point $P$, the feet $P_a$, $P_b$, $P_c$ are collinear exactly when $P$ lies on $\Gamma$.
:::

::: proof
*Case 1: $P$ is a vertex.* Then two feet coincide, so the feet are collinear, and $P$ is on $\Gamma$.

*Case 2: $P$ is on a side line but not a vertex,* say on $BC$. A line meets $\Gamma$ at most twice (@cor:cir-line-twice), so $P$ is not on $\Gamma$. We show that the feet are not collinear. Here $P_a = P$. The feet $P_b$ and $P_c$ differ from $P$, since otherwise $P$ is on two side lines and is a vertex. If $P_b = P_c$, this point is $A$, and $PA$ is perpendicular to both $CA$ and $AB$, which is impossible. So $P$, $P_b$, $P_c$ are three different points. With $A$, they lie on the circle with the diameter $PA$ (@cor:cir-semicircle (b)). By @cor:cir-line-twice they are not collinear.

*Case 3: $P$ is on no side line.* Then no foot is $P$. The feet are different: $P_a = P_b$ would be the vertex $C$, and $PC$ would be perpendicular to two side lines. We claim
$$ \measuredangle(P_a P_b, P_a P) \equiv \measuredangle(CA, CP) . \qquad (1) $$
If $P_a = C$, the line $P_a P_b$ is $CA$ and (1) is clear. If $P_b = C$, then both sides of (1) are $90^\circ$, since $P_a P \perp BC$ and $CP \perp CA$. Otherwise $P_a$ and $P_b$ lie on the circle with the diameter $PC$, together with $C$ and $P$. The point $C$ is not on the line $P P_b$, because $P_b \ne C$. The point $P_a$ is not on it either, by @cor:cir-line-twice for that circle. Then @thm:dan-concyclic gives $\measuredangle P_b P_a P \equiv \measuredangle P_b C P$, which is (1). In the same way, with $B$ in place of $C$,
$$ \measuredangle(P_a P_c, P_a P) \equiv \measuredangle(BA, BP) . \qquad (2) $$
By @cor:dan-collinear with the line $P_a P$, the feet are collinear exactly when the left sides of (1) and (2) agree. This holds exactly when $\measuredangle ACP \equiv \measuredangle ABP$. The points $B$ and $C$ are not on the line $AP$. So by @thm:dan-concyclic this holds exactly when $A$, $P$, $B$, $C$ are concyclic, that is, when $P$ is on $\Gamma$.
:::

For a point $P$ of $\Gamma$ that is not a vertex, Case 3 applies, and the three different feet lie on one line. This line is the **Simson line** of $P$. For $P = A$ the feet are $A$, $A$ and the foot of the altitude from $A$, and the natural line through them is the altitude from $A$.

The name honours Robert Simson, but the line appears first in a paper of William Wallace in 1799 [@oconnor2005wa].

## The Simson line bisects $PH$

::: figure fig:tcc-simson {fig=g24-tcc-simson width=0.55}
The Simson line of a point $P$ of the circumcircle, with the feet $P_a$, $P_b$, $P_c$. It crosses the dashed segment $PH$ at its midpoint $X$.
:::

::: proposition prop:tcc-simson-midpoint (The Simson line and the orthocentre) {lean="none: G24 writes no Lean; the proof is a directed angle chase and a midpoint computation"}
Let $P$ be a point of $\Gamma$ that is not a vertex. The Simson line of $P$ passes through the midpoint $X$ of $PH$.
:::

::: proof
Let $Q_a$ and $Q_b$ be the reflections of $P$ in $BC$ and $CA$. They are different, because their midpoints with $P$ are $P_a \ne P_b$. Let $H_a$ and $H_b$ be the reflections of $H$ in $BC$ and $CA$. They lie on $\Gamma$ by @thm:cyq-reflect-orthocentre (a). First we show that $Q_a$, $Q_b$, $H$ are collinear.

If $P = H_a$, then $Q_a = H$, and the claim is clear; the same holds if $P = H_b$. Otherwise the reflection in $BC$ maps the line $PH_a$ to the line $Q_a H$. Let $h$ be the altitude from $A$; it passes through $H$ and $H_a$. By @prop:dan-reflection (b) and @prop:dan-laws,
$$ \measuredangle(BC, Q_a H) \equiv \measuredangle(PH_a, BC) \equiv \measuredangle(PH_a, h) + 90^\circ . $$
We claim $\measuredangle(PH_a, h) \equiv \measuredangle PCA$. If $H_a = C$, this is clear. If $H_a = A$, then the foot $D$ of $h$ is the midpoint of $AH$, so $\overrightarrow{AD} = \tfrac12 \overrightarrow{AH} = \overrightarrow{OM_a}$ by @prop:tcc-ah-om. Hence $\overrightarrow{AO} = \overrightarrow{DM_a}$, and $AO \parallel BC$, so $h \perp OA$. By @thm:cir-tangent-radius (a), $h$ is the tangent at $A$, and the claim is @prop:dan-tangent. Otherwise $h = AH_a$, and the claim is @thm:dan-concyclic for $P$, $A$, $H_a$, $C$ on $\Gamma$. The same steps with the reflection in $CA$ give $\measuredangle(CA, Q_b H) \equiv \measuredangle PCB + 90^\circ$. Now
$$ \measuredangle(Q_a H, Q_b H) \equiv \measuredangle(Q_a H, BC) + \measuredangle(BC, CA) + \measuredangle(CA, Q_b H) \equiv - \measuredangle PCA + \measuredangle BCA + \measuredangle PCB \equiv 0 , $$
since $\measuredangle PCB + \measuredangle BCA \equiv \measuredangle PCA$. The lines $Q_a H$ and $Q_b H$ share $H$, so they are equal, and $Q_a$, $Q_b$, $H$ are collinear.

So $\mathbf{h} = \mathbf{q}_a + t (\mathbf{q}_b - \mathbf{q}_a)$ for a number $t$. By @prop:midpoint-vector, $\mathbf{p}_a = \tfrac12 (\mathbf{p} + \mathbf{q}_a)$, $\mathbf{p}_b = \tfrac12 (\mathbf{p} + \mathbf{q}_b)$ and $\mathbf{x} = \tfrac12 (\mathbf{p} + \mathbf{h})$. Then $\mathbf{x} = \mathbf{p}_a + t (\mathbf{p}_b - \mathbf{p}_a)$, so $X$ is on the line $P_a P_b$.
:::

By @ex:tcc-half-way, the point $X$ is also on the nine-point circle. At a vertex the statement still holds: for $P = A$, the midpoint of $AH$ is $A_1$, and it lies on the altitude from $A$.

::: check chk:tcc-simson
1. Let $ABC$ have the right angle at $C$, and let $P$ be the point of $\Gamma$ opposite to $C$. Find the feet $P_a$, $P_b$ and the Simson line.
2. A triangle has $R = 5$ and $a = 6$. A point $P$ has $\lvert PA \rvert = 4$. Find $\lvert P_b P_c \rvert$.
3. Why does Case 2 of the proof of @thm:tcc-simson need its own argument?
:::
