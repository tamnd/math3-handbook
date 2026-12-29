---
title: Menelaus's theorem
---

Now take three points $D$, $E$, $F$ on the side lines, and ask whether they lie on one line. The same three ratios answer, with the product $-1$ in place of $1$. Two points of the line give all three ratios by @lem:cev-area-ratio (a).

## The theorem

::: theorem thm:cev-menelaus (Menelaus's theorem) {lean="none: G24 writes no Lean; the proof is a computation with signed areas"}
(a) Let $D$, $E$, $F$ be points of the lines $BC$, $CA$, $AB$, none of them a vertex of $ABC$. Then $D$, $E$, $F$ lie on one line exactly when
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AF}}{\overline{FB}} = -1 . $$ {#eq:cev-menelaus}

(b) Let $D$ be a point of the line $BC$ and $E$ a point of the line $CA$, neither of them a vertex. Then $DE$ is parallel to $AB$ exactly when
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} = 1 . $$
:::

This is **Menelaus's theorem**. Part (b) is the case where the third point is missing: the line $DE$ meets $AB$ nowhere.

::: proof
(b) The points $D$ and $E$ are different, because the lines $BC$ and $CA$ meet only at $C$. By linearity of the bracket, $2[ABE] - 2[ABD] = [B - A, E - D]$. This is $0$ exactly when $E - D$ is a multiple of $B - A$, that is, when the line $DE$ has the inclination of $AB$ (@lem:dan-direction (a)). The line $DE$ is not $AB$, because $D \ne B$. So by (iii) of @prop:dan-laws, $DE \parallel AB$ exactly when $[ABD] = [ABE]$.

Now use (a) of @lem:cev-area-ratio with $\ell = AB$. This line meets $BC$ only at $B$ and $CA$ only at $A$, so
$$ \frac{\overline{BD}}{\overline{BC}} = \frac{[ABD]}{[ABC]} , \qquad \frac{\overline{AE}}{\overline{AC}} = \frac{[ABE]}{[ABC]} . $$
Put $x = \overline{BD}/\overline{DC}$ and $y = \overline{CE}/\overline{EA}$. As $\overline{BC} = \overline{BD} + \overline{DC}$ and $\overline{AC} = \overline{AE} + \overline{EC}$, the two quotients are $x/(x + 1)$ and $1/(1 + y)$. Neither ratio is $-1$. So $[ABD] = [ABE]$ exactly when $x(1 + y) = x + 1$, that is, when $xy = 1$.

(a) Let $D$, $E$, $F$ lie on a line $\ell$. If $\ell$ were the line $BC$, then $E$ would be on $BC$ and $CA$, so $E = C$. In the same way $\ell$ is no side line, and it meets each side line at one point only. So $\ell$ contains no vertex: if $A$ were on $\ell$, then $A$ and $F$ would be two common points of $\ell$ and $AB$. The points $D$ and $E$ are different, as in (b). Apply (a) of @lem:cev-area-ratio three times with $X = D$ and $Y = E$:
$$ \frac{\overline{DB}}{\overline{DC}} = \frac{[DEB]}{[DEC]} , \qquad \frac{\overline{EC}}{\overline{EA}} = \frac{[DEC]}{[DEA]} , \qquad \frac{\overline{FA}}{\overline{FB}} = \frac{[DEA]}{[DEB]} . $$
The three areas are nonzero, and the product is $1$. Each ratio changes its sign when we turn its first length: $\overline{BD} = -\overline{DB}$. So the product of @eq:cev-menelaus is $(-1)^3 = -1$.

Conversely, let the product be $-1$. If the line $DE$ were parallel to $AB$, then the first two ratios would have the product $1$ by (b), and $\overline{AF}/\overline{FB} = -1$, which no point has. So $DE$ meets $AB$ at one point $F'$. If $F' = A$, the line $DE$ would be the line $EA = CA$, and $D$ would be on $CA$, so $D = C$. In the same way $F' \ne B$. By the first part, $D$, $E$, $F'$ give the product $-1$. So $\overline{AF'}/\overline{F'B} = \overline{AF}/\overline{FB}$, and $F' = F$ by @prop:rax-signed-ratio.
:::

The product $-1$ is negative, so one or three of the ratios are negative. A line that avoids the vertices meets two sides inside or none (@fig:cev-menelaus).

::: figure fig:cev-menelaus {fig=g24-cev-menelaus width=0.9}
(a) The line crosses the sides $CA$ and $AB$ and meets the line $BC$ at $D$ outside the side. (b) The line misses the triangle and meets the three side lines outside the sides.
:::

::: pitfall pit:cev-sign (Lengths without signs)
With unsigned lengths both theorems say the same thing: the product $\frac{BD}{DC} \cdot \frac{CE}{EA} \cdot \frac{AF}{FB}$ is $1$. So this product cannot tell three concurrent lines from three collinear points. Let $D$ be the midpoint of $BC$ and $\lvert CE \rvert = 2\lvert EA \rvert$ with $E$ inside $CA$. Two points $F$ of the line $AB$ have $\lvert AF \rvert / \lvert FB \rvert = \tfrac12$. The point inside the side gives three concurrent cevians, and the point outside gives a line through $D$ and $E$. Keep the signs, or prove the positions in another way.
:::

## A median and a cevian

::: example ex:cev-median (A cevian cuts a median)
Let $D$ be the midpoint of $BC$, let $E$ be a point of the line $CA$, not a vertex, and let $q = \overline{CE}/\overline{EA}$. Suppose that the line $BE$ meets the line $AD$ at $P$. Prove that $\overline{AP}/\overline{PD} = 2/q$.
:::

The points $P$, $E$, $B$ of the line $BE$ lie on the three side lines $AD$, $CA$, $DC$ of the triangle $ADC$. So Menelaus's theorem in the triangle $ADC$ gives one equation with the unknown ratio.

::: proof
The point $P$ is not $A$, since then $BE$ would be the line $AB$ and $E = A$. It is not $D$, since then $BE = BC$ and $E = C$. The point $B$ is on the line $DC$ and is not $D$ or $C$. So (a) of @thm:cev-menelaus applies to the triangle $ADC$ and the points $P$, $B$, $E$ of its side lines $AD$, $DC$, $CA$:
$$ \frac{\overline{AP}}{\overline{PD}} \cdot \frac{\overline{DB}}{\overline{BC}} \cdot \frac{\overline{CE}}{\overline{EA}} = -1 . $$
As $D$ is the midpoint, $\overline{DB} = -\overline{DC}$ and $\overline{BC} = 2\,\overline{DC}$, so the middle ratio is $-\tfrac12$. Thus $\overline{AP}/\overline{PD} = 2/q$.
:::

For $q = 2$ this is the result $\overline{AP}/\overline{PD} = 1$ of @ex:cev-two-cevians. For $q = -2$ the formula would give $-1$, which no point has. Then $BE$ is parallel to $AD$, and there is no $P$.

::: check chk:cev-menelaus
1. The points $D$ and $E$ are the midpoints of $BC$ and $CA$. Which point $F$ of the line $AB$ is on the line $DE$?
2. Let $\overline{BD}/\overline{DC} = 2$ and $\overline{CE}/\overline{EA} = 3$. Find $\overline{AF}/\overline{FB}$ for the point $F$ of the line $DE$, and say where $F$ is.
3. Can a line meet the three side lines at points inside the three sides?
:::
