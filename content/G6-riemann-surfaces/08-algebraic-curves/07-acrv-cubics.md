---
title: Smooth cubics
---

In genus $1$ a compact surface is a torus, a plane cubic and an abelian group.

::: proposition prop:acrv-cubic (Genus 1 and smooth cubics) {lean="none: the proof uses the theorem that a surface of genus 1 is a torus and the cubic model from the Riemann-Roch theorem, which Mathlib does not have"}
A compact Riemann surface has genus $1$ if and only if it is biholomorphic to a smooth projective plane curve of degree $3$. In that case it is biholomorphic to a torus $\mathbb{C}/\Lambda$.
:::

::: proof
A surface of genus $1$ is a smooth plane cubic by @prop:rroc-genus-one-cubic, and it is a torus by @thm:ajac-genus-one. A smooth plane cubic has genus $1$ by @eq:acrv-plane-genus with $d = 3$.
:::

So a smooth plane cubic $C$ has no parametrization by rational functions. A holomorphic map $\mathbb{P}^1 \to C$ of degree $n \geq 1$ would give $-2 = n \cdot 0 + r$ with $r \geq 0$ in @eq:brc-riemann-hurwitz. The cubic with a node in @fig:acrv-projection has the parametrization $(s^2 - 1, s^3 - s)$, but its genus is $0$.

## The group law

Let $C$ be a smooth plane cubic. By @prop:acrv-plane-genus the divisor of a line on $C$ has degree $3$. We say that a line meets $C$ in $P, Q, R$ if its divisor is $P + Q + R$. Two of the points are equal if the line is a tangent. A *flex* is a point $O$ such that $3O$ is the divisor of a line.

::: proposition prop:acrv-group-law (Three points on a line) {lean="none: the proof uses the theorem of Abel and the theorem that a surface of genus 1 is a torus, which Mathlib does not have"}
Let $C$ be a smooth plane cubic, let $O \in C$, and let $A \colon C \to \mathbb{C}/\Lambda$ be the biholomorphic map of @thm:ajac-genus-one with the base point $O$. There is an $s \in \mathbb{C}/\Lambda$ such that for all $P, Q, R \in C$
$$ P + Q + R \text{ is the divisor of a line} \iff A(P) + A(Q) + A(R) = s . $$ {#eq:acrv-group-law}
We have $s = 0$ if and only if $O$ is a flex. The cubic $C$ has exactly $9$ flexes.
:::

::: proof
Let $H = P_0 + Q_0 + R_0$ be the divisor of the line $L_0 = 0$, and let $s = A(P_0) + A(Q_0) + A(R_0)$. If $D = P + Q + R$ is the divisor of $L = 0$, then $D - H = \operatorname{div}(L/L_0)$, and @thm:ajac-abel gives $A(P) + A(Q) + A(R) = s$. Conversely, let this equation hold. Then $D - H = \operatorname{div} f$ by the same theorem, and $f \in L(H)$. By @prop:rroc-large-degree, $l(H) = 3$. The functions $L/L_0$ for the linear forms $L$ form a subspace of $L(H)$ of dimension $3$, since $C$ lies in no line. So $f = L/L_0$ for some $L$, and $D$ is the divisor of the line $L = 0$.

A point $P$ is a flex if and only if $3 A(P) = s$. For $P = O$ this says $s = 0$. The equation $3a = s$ has $9$ solutions $a$ in $\mathbb{C}/\Lambda$: from one of them we get the others by adding the classes of $\frac{1}{3} \Lambda$.
:::

Choose a flex $O$, and carry the addition of $\mathbb{C}/\Lambda$ to $C$ by $A$. Then $O$ is the zero element, and

- three points of $C$ have the sum $O$ if and only if they are the points where a line meets $C$;
- $-P$ is the third point on the line through $O$ and $P$;
- $P + Q = -R$, where $R$ is the third point on the line through $P$ and $Q$.

For $P = O$ or $P = Q$ the line is the tangent. This is the chord and tangent rule (@fig:acrv-chord). The rule is associative, since addition in $\mathbb{C}/\Lambda$ is. The choice of a flex matters: with another origin the three points on a line have the constant sum $s$, and the rule changes (@exr:acrv-origin). On $Y^2 Z = 4 X^3 - g_2 X Z^2 - g_3 Z^3$ the point $(0 : 1 : 0)$ is a flex, since $Z = 0$ gives $X^3 = 0$, and we get the rule of @prop:divl-torus-cubic. In coordinates this is @thm:ell-addition.

::: figure fig:acrv-chord {fig=g6-acrv-chord width=0.95}
Addition on a cubic and on a torus. (a) The real points of $y^2 = x^3 + 1$ with the line through $P$, $Q$ and $R$. The dashed vertical line passes through $O$ at infinity and takes $R$ to $P + Q$. (b) The torus as a parallelogram with its sides glued, with the points $0, u, \dots, 5u$ for an element $u$ of order $6$. The three filled points belong to $P$, $Q$ and $R$, and their sum is $0$. The open point belongs to $P + Q$.
:::

::: example ex:acrv-chord (A subgroup of order 6)
On $y^2 = x^3 + 1$ with $O = (0 : 1 : 0)$ let $R = (2, 3)$. The line $y = x + 1$ meets the curve where $x^3 + 1 = (x + 1)^2$, that is, $x (x + 1)(x - 2) = 0$. So $(0, 1) + (-1, 0) + (2, 3) = O$. The tangent at $R$ has the slope $3 \cdot 4/(2 \cdot 3) = 2$. The line $y = 2x - 1$ gives $x^3 + 1 = (2x - 1)^2$, that is, $x (x - 2)^2 = 0$. The third point is $(0, -1)$, so $2R = (0, 1)$. The tangent at $(0, 1)$ is $y = 1$, with $x^3 = 0$. So $(0, 1)$ is a flex, and $3 (0, 1) = O$. The point $(-1, 0)$ has the order $2$. Hence $R$ has the order $6$, and its multiples are $(2, 3), (0, 1), (-1, 0), (0, -1), (2, -3), O$.
:::

::: check chk:acrv-cubics
1. On $y^2 = x^3 + 1$ with $O = (0 : 1 : 0)$, find $(0, 1) + (-1, 0)$.
2. Let $h$ have degree $3$ and distinct roots. Which points $P$ of $y^2 = h(x)$ have $2P = O$ for $O = (0 : 1 : 0)$?
3. Show that $O = (1 : -1 : 0)$ is a flex of $x^3 + y^3 + z^3 = 0$, and find $-(x : y : z)$.
:::
