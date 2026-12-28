---
title: What stands opposite to H⁰
---

## Two rows of numbers

Let $k$ be a field, and let $C \subset \mathbb{P}^2_k$ be the zero scheme of a form $f$ of degree $4$. Let $S_m$ be the space of the forms of degree $m$ in three variables, with $S_m = 0$ for $m < 0$. The sequence $0 \to \mathcal{O}(m - 4) \to \mathcal{O}(m) \to \mathcal{O}_C(m) \to 0$ and @thm:cpsp-cohomology give
$$ h^0(\mathcal{O}_C(m)) = \dim S_m - \dim S_{m-4} , \qquad h^1(\mathcal{O}_C(m)) = h^2(\mathcal{O}(m - 4)) - h^2(\mathcal{O}(m)) . $$
Also $h^2(\mathcal{O}(m)) = \dim S_{-m-3}$. So we can fill a table.

| $m$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0(\mathcal{O}_C(m))$ | $0$ | $0$ | $0$ | $1$ | $3$ | $6$ | $10$ | $14$ |
| $h^1(\mathcal{O}_C(m))$ | $14$ | $10$ | $6$ | $3$ | $1$ | $0$ | $0$ | $0$ |

The formulas prove the symmetry in one line. We have $h^2(\mathcal{O}(m - 4)) = \dim S_{1-m}$ and $h^2(\mathcal{O}(m)) = \dim S_{-m-3}$, and therefore
$$ h^1(\mathcal{O}_C(m)) = \dim S_{1-m} - \dim S_{(1-m)-4} = h^0(\mathcal{O}_C(1 - m)) . $$ {#eq:sdua-quartic}

If $C$ is smooth, then $\omega_C \cong \mathcal{O}_C(1)$ by @cor:smo-hypersurface, and the right side is $h^0(\omega_C \otimes \mathcal{O}_C(-m))$. But the proof did not use that $C$ is smooth. It works for $f = x_0^4$ too. So some sheaf plays the role of $\omega_C$ on each plane curve, and here it is $\mathcal{O}_C(1)$.

## Two planes that meet in one point

Does every projective scheme have such a sheaf? In $\mathbb{P}^4_k$ let $Y_1$ be the plane $x_0 = x_1 = 0$ and $Y_2$ the plane $x_2 = x_3 = 0$. They meet in the one point $P = (0 : 0 : 0 : 0 : 1)$ (@fig:sdua-planes, left). Let $X = Y_1 \cup Y_2$, with the ideal $(x_0, x_1) \cap (x_2, x_3) = (x_0x_2, x_0x_3, x_1x_2, x_1x_3)$. Near $P$ we divide by $x_4$, and for two ideals $I$, $J$ of a ring $A$ the sequence $0 \to A/(I \cap J) \to A/I \oplus A/J \to A/(I + J) \to 0$ is exact. Its second map sends $(a, b)$ to $a - b$. Here $I + J$ is the maximal ideal of $P$. So on $X$ there is an exact sequence
$$ 0 \to \mathcal{O}_X \to \mathcal{O}_{Y_1} \oplus \mathcal{O}_{Y_2} \to k(P) \to 0 , $$ {#eq:sdua-planes}
where $k(P)$ is the sheaf with the one stalk $k$ at $P$. A twist by $\mathcal{O}(-q)$ does not change $k(P)$.

::: figure fig:sdua-planes {fig=g14-sdua-planes width=0.95}
Left: two planes in $\mathbb{P}^4$ with one common point. Right: two planes in $\mathbb{P}^3$ with a common line. Duality in all degrees fails for the left scheme and holds for the right one.
:::

Let $q \geq 1$. The planes have $h^0(\mathcal{O}_{Y_i}(-q)) = h^1(\mathcal{O}_{Y_i}(-q)) = 0$. So the long exact sequence of @eq:sdua-planes gives
$$ h^1(\mathcal{O}_X(-q)) = 1 , \qquad h^2(\mathcal{O}_X(-q)) = 2\binom{q - 1}{2} \qquad \text{for all } q \geq 1 . $$ {#eq:sdua-planes-numbers}
The first number does not depend on $q$. This is bad for duality. Suppose that a coherent sheaf $\omega$ on $X$ satisfies $h^1(\mathcal{O}_X(-q)) = h^1(\omega(q))$ for all $q$, as $2 - 1 = 1$ would demand. By @thm:sfin-serre the right side is $0$ for all large $q$. The left side is $1$. So there is no such $\omega$.

For the top degree there is hope. The number $h^2(\mathcal{O}_X(-q))$ is the sum of the numbers $h^0(\mathcal{O}_{Y_i}(q - 3))$ of the two planes, and $\omega_{Y_i} = \mathcal{O}_{Y_i}(-3)$. So the sheaf $\omega_{Y_1} \oplus \omega_{Y_2}$ stands opposite to $\mathcal{O}_X$ in the degrees $2$ and $0$.

## The question

*Which projective schemes have a duality, in which degrees, and with which sheaf?*

The answer has three parts. In Section 5.4 we prove that every projective scheme $X$ over $k$ has a sheaf $\omega^\circ_X$ that gives duality between the top degree and the degree $0$. In Section 5.6 we prove that the duality holds in all degrees exactly if $X$ is Cohen-Macaulay and all its components have the same dimension. The point $P$ above violates it, and Section 5.5 shows why. Section 5.7 computes $\omega^\circ_X$.

::: check chk:sdua-opening

1. Write the table for a plane cubic and $-2 \leq m \leq 2$. Which $m'$ stands opposite to $m$?
2. Let $X \subset \mathbb{P}^3$ be the union of two different planes. Find $h^1(\mathcal{O}_X(-q))$ for all $q \geq 1$.
3. Let $X$ be the disjoint union of a line and a point. Find $h^0(\mathcal{O}_X(-q))$ for $q \geq 1$. Can a coherent sheaf $\omega$ on $X$ satisfy $h^0(\mathcal{O}_X(-q)) = h^1(\omega(q))$ for all $q$?
:::
