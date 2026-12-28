---
title: Euler's relation
---

S16 found the distance from $O$ to $H$ with the Euler line. The distance from $O$ to $I$ needs another idea. The power of $I$ for the circumcircle $\Gamma$ is $\lvert OI \rvert^2 - R^2$. The chord of $\Gamma$ through $I$ along the bisector from $A$ has the ends $A$ and $L$, and @sec:tcc-excentral gives both lengths $\lvert IA \rvert$ and $\lvert IL \rvert$.

::: figure fig:tcc-euler-relation {fig=g24-tcc-euler-relation width=0.5}
The chord $AL$ of the circumcircle passes through $I$, and the line goes on to $I_a$. The dashed circle with the centre $L$ passes through $B$, $C$, $I$ and $I_a$.
:::

::: theorem thm:tcc-euler-relation (Euler's relation) {lean="none: G24 writes no Lean; the proof is the power of a point"}
In every triangle,

(a) $\lvert OI \rvert^2 = R^2 - 2Rr$;

(b) $\lvert OI_a \rvert^2 = R^2 + 2R r_a$, and in the same way for $I_b$ and $I_c$;

(c) $R \ge 2r$, with equality exactly when the triangle is equilateral.
:::

::: proof
By @prop:tcc-exradius (a) and @cor:tcc-incentre-excentre (b), the points lie on the bisector ray from $A$ in the order $A$, $I$, $L$, $I_a$. Their distances from $A$ are $(s - a)/\cos \tfrac{A}{2}$, $(2s - a) / (2 \cos \tfrac{A}{2})$ and $s / \cos \tfrac{A}{2}$. The right triangle $AFI$ has the leg $r$ opposite the angle $\tfrac{A}{2}$, so $\lvert IA \rvert = r / \sin \tfrac{A}{2}$. In the same way $\lvert I_a A \rvert = r_a / \sin \tfrac{A}{2}$. By @ex:tcc-ii-a, $\lvert IL \rvert = \lvert I_a L \rvert = 2R \sin \tfrac{A}{2}$.

(a) The line $AI$ meets $\Gamma$ at $A$ and $L$, and $I$ is between them. By @prop:rax-power, the directed lengths $\overline{IA}$ and $\overline{IL}$ have opposite signs, and
$$ \lvert OI \rvert^2 - R^2 = \overline{IA} \cdot \overline{IL} = - \frac{r}{\sin \frac{A}{2}} \cdot 2R \sin \tfrac{A}{2} = -2Rr . $$

(b) Now $A$ and $L$ are on the same side of $I_a$, so the product is positive:
$$ \lvert OI_a \rvert^2 - R^2 = \overline{I_a A} \cdot \overline{I_a L} = \frac{r_a}{\sin \frac{A}{2}} \cdot 2R \sin \tfrac{A}{2} = 2R r_a . $$

(c) By (a), $R(R - 2r) = \lvert OI \rvert^2 \ge 0$, and $R > 0$, so $R \ge 2r$. Equality holds exactly when $O = I$. In an equilateral triangle the centres are one point (@ex:ctr-isosceles-centres). Conversely, let $O = I$. Then $O$ is at the distance $r > 0$ from each side line, so no side is a diameter. By @thm:cir-chord-perp (b), the foot of the perpendicular from $O$ to a side is its midpoint. So by @thm:pyt-similar each half side is $\sqrt{R^2 - r^2}$, and the three sides are equal.
:::

The numbers of the triangle with the sides $13$, $14$, $15$ test (a): there $R = \tfrac{65}{8}$ and $r = 4$, so $\lvert OI \rvert^2 = \tfrac{4225}{64} - 65 = \tfrac{65}{64}$. By (b), every excentre is outside $\Gamma$.

::: example ex:tcc-incircle-inside (The incircle lies inside the circumcircle)
Prove that every point of the incircle is inside the circumcircle.
:::

*How the figure leads to the idea.* In @fig:tcc-euler-relation the incircle is not drawn, but its centre $I$ is near $O$ and $r$ is small. The farthest point of the incircle from $O$ is at the distance $\lvert OI \rvert + r$. So we compare $\lvert OI \rvert + r$ with $R$.

::: proof
Let $P$ be a point of the incircle. By the triangle inequality, $\lvert OP \rvert \le \lvert OI \rvert + \lvert IP \rvert = \lvert OI \rvert + r$; this holds also when $O$, $I$, $P$ are collinear. By @thm:tcc-euler-relation (a) and (c), $R - r \ge r > 0$ and
$$ \lvert OI \rvert^2 = R^2 - 2Rr < R^2 - 2Rr + r^2 = (R - r)^2 . $$
So $\lvert OI \rvert < R - r$, and $\lvert OP \rvert < R$.
:::

The proof gives $\lvert OI \rvert < R - r$. @exr:tcc-poncelet goes further. If $\Gamma$ and the incircle belong to one triangle, then each point of $\Gamma$ is a vertex of a triangle with the same two circles.

::: check chk:tcc-euler-relation
1. A triangle has $R = 5$ and $r = 2$. Find $\lvert OI \rvert$.
2. Is there a triangle with $R = 3$ and $r = 2$?
3. A right triangle has the legs $3$ and $4$. Find $R$, $r$ and $\lvert OI \rvert$, and check the answer with coordinates.
:::
