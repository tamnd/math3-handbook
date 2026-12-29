---
title: Directed lengths
---

S16 proves that a line through $P$ that meets a circle at $A$ and $B$ gives $\lvert PA \rvert \cdot \lvert PB \rvert = \lvert \lvert OP \rvert^2 - \rho^2 \rvert$ (@prop:cir-power). Here $O$ and $\rho$ are the centre and the radius. The absolute value hides whether $P$ is between $A$ and $B$, that is, whether $P$ is inside the circle. A test for four points on a circle needs this fact. Chapter 1 put a sign on angles to remove such cases. This section puts a sign on lengths along a line.

## The definition and the rules

A ruler on a line $\ell$ is a matching of its points with the real numbers, as in Axiom 2 of S16 (@def:prf-axiom-ruler). We write $x(P)$ for the number of $P$. The numbers increase in one direction along the line.

::: definition def:rax-directed-length (Directed length) {lean="none: G24 writes no Lean"}
Let $\ell$ be a line with a ruler $x$. For two points $A$ and $B$ of $\ell$, the **directed length** from $A$ to $B$ is the number
$$ \overline{AB} = x(B) - x(A) . $$
:::

::: lemma lem:rax-directed-rules (Rules for directed lengths) {lean="none: G24 writes no Lean"}
Let $A$, $B$, $C$ be points of a line $\ell$ with a ruler.

(a) $\lvert \overline{AB} \rvert = \lvert AB \rvert$, $\overline{BA} = -\overline{AB}$, and $\overline{AA} = 0$.

(b) $\overline{AB} + \overline{BC} = \overline{AC}$.

(c) If a second ruler on $\ell$ is used, then either every directed length stays the same, or every directed length changes its sign. So a product of two directed lengths on $\ell$, and a ratio of two of them, do not depend on the ruler.

(d) Let $P$ be a point of $\ell$ other than $A$ and $B$, with $A \ne B$. Then $P$ is between $A$ and $B$ exactly when $\overline{PA} \cdot \overline{PB} < 0$.
:::

::: proof
(a) Axiom 2 gives $\lvert AB \rvert = \lvert x(B) - x(A) \rvert$. The other two rules are clear from the definition.

(b) $(x(B) - x(A)) + (x(C) - x(B)) = x(C) - x(A)$.

(c) Let $y$ be a second ruler. Let $E$ and $F$ be the points with $x(E) = 0$ and $x(F) = 1$, and let $\varepsilon = y(F) - y(E)$. By Axiom 2, $\varepsilon = 1$ or $\varepsilon = -1$. For a point $P$, put $p = x(P)$ and $q = \varepsilon (y(P) - y(E))$. As $\varepsilon^2 = 1$, we have $q - 1 = \varepsilon (y(P) - y(F))$. Axiom 2 gives $\lvert q \rvert = \lvert p \rvert$ and $\lvert q - 1 \rvert = \lvert p - 1 \rvert$, so $q^2 = p^2$ and $q^2 - 2q = p^2 - 2p$, and $q = p$. Thus $y(P) = \varepsilon x(P) + y(E)$ for every $P$, and each directed length for $y$ is $\varepsilon$ times the one for $x$. In a product of two the factor is $\varepsilon^2 = 1$, and in a ratio it cancels.

(d) Write $a$, $b$, $p$ for the numbers of $A$, $B$, $P$. The product $(a - p)(b - p)$ is negative exactly when one factor is positive and the other negative, that is, when $a < p < b$ or $b < p < a$. By @prop:prf-between-numbers, this holds exactly when $P$ is between $A$ and $B$.
:::

By rule (c), a product or a ratio of two directed lengths on one line does not depend on the ruler. When a formula contains only such products and ratios, we do not name the ruler. When it contains one directed length, as in @lem:rax-difference, we say which direction is positive. Directed lengths on two lines that cross have no common direction, and we never compare them.

## The signed ratio

A point $P$ of the line $AB$ divides the segment $AB$ in two parts. The ratio of the parts, with a sign, fixes the point.

::: proposition prop:rax-signed-ratio (The signed ratio) {lean="none: G24 writes no Lean"}
Let $A \ne B$ be points of a line $\ell$. For each point $P$ of $\ell$ other than $B$, put $r(P) = \overline{AP} / \overline{PB}$. Then $r$ takes every real value except $-1$, and each value at exactly one point. Also $r(P) > 0$ exactly when $P$ is between $A$ and $B$, and $r(P) < -1$ exactly when $B$ is between $A$ and $P$.
:::

@fig:rax-signed-ratio shows the sign of $r$ on the line, and the graph of $r$.

::: figure fig:rax-signed-ratio {fig=g24-rax-signed-ratio width=0.95}
(a) The sign of $r(P)$ on the three pieces of the line $AB$. (b) The graph of $r$ for $A$ at $0$ and $B$ at $1$. It never meets the dashed line at the height $-1$.
:::

::: proof
We choose the ruler with $A$ at $0$ and $B$ at a number $d > 0$ (Axiom 2 (c)); by rule (c) of @lem:rax-directed-rules the ratio does not change. For $P$ at $x \ne d$, the equation $r(P) = k$ says $x = k(d - x)$, that is, $(1 + k)\,x = kd$. For $k = -1$ this says $0 = -d$, which is false. For $k \ne -1$ the only solution is $x = kd/(1 + k)$, and it is not $d$.

For the signs, if $0 < x < d$, both $x$ and $d - x$ are positive, so $r(P) > 0$. If $x > d$, then $r(P) = -x/(x - d) < -1$. If $x \le 0$, then $-1 < r(P) \le 0$. By @prop:prf-between-numbers these are the positions of $P$ in the statement. @fig:rax-signed-ratio (a) shows the three pieces.
:::

The midpoint of $AB$ has the ratio $1$. The missing value $-1$ belongs to a point at infinity, which Chapter 11 adds to the line.

## A first computation

::: example ex:rax-midpoint (The product and the midpoint)
Let $M$ be the midpoint of a segment $AB$, and let $P$ be a point of the line $AB$. Prove that
$$ \overline{PA} \cdot \overline{PB} = \overline{PM}^2 - \overline{MA}^2 . $$
:::

*How the figure leads to the idea.* Draw $P$ outside the segment and then inside it. Outside, $\lvert PA \rvert$ and $\lvert PB \rvert$ are $\lvert PM \rvert - \lvert MA \rvert$ and $\lvert PM \rvert + \lvert MA \rvert$, in some order. Inside, they are $\lvert MA \rvert - \lvert PM \rvert$ and $\lvert MA \rvert + \lvert PM \rvert$. Each product is a difference of two squares, and directed lengths make the two pictures one computation.

::: proof
As $M$ is the midpoint, $\overline{MB} = \overline{AM} = -\overline{MA}$. By rule (b) of @lem:rax-directed-rules, $\overline{PA} = \overline{PM} + \overline{MA}$ and $\overline{PB} = \overline{PM} + \overline{MB} = \overline{PM} - \overline{MA}$. The product of the two right sides is $\overline{PM}^2 - \overline{MA}^2$.
:::

The identity holds for every position of $P$. By rule (a) its right side is $\lvert PM \rvert^2 - \lvert MA \rvert^2$, with no direction in it. @sec:rax-power uses it to compute the power.

::: check chk:rax-directed-lengths
1. On a line with a ruler, $A$, $B$, $C$, $D$ have the numbers $-2$, $1$, $3$, $7$. Find $\overline{AC}$, $\overline{CA}$, $\overline{BD} + \overline{DA}$, and the ratio $r(C) = \overline{AC}/\overline{CB}$.
2. For $A$ at $0$ and $B$ at $6$, find the points $P$ with $r(P) = 2$, $r(P) = -3$ and $r(P) = -\tfrac12$.
3. Explain why the sign of $\overline{AB}$ depends on the ruler, while $\overline{AB} \cdot \overline{AC}$ does not.
:::
