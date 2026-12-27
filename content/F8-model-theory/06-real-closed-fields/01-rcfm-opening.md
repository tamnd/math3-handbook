---
title: Counting roots by signs
---

This section does two computations over the real numbers. The first one counts roots without solving an equation. The second one removes a quantifier "for all $x$" from a statement about a quartic. The rest of the chapter shows that both work in general.

## A chain of polynomials

Let $p(x) = x^3 - 3x + 1$. We make a list of polynomials. The first one is $p$, the second one is the derivative $p' = 3x^2 - 3$. Each further member is the negative of the remainder when we divide the member before the last by the last one. Division with remainder gives
$$ x^3 - 3x + 1 = \tfrac{1}{3} x \, (3x^2 - 3) + (-2x + 1) , \qquad 3x^2 - 3 = \left(\tfrac{3}{2} x + \tfrac{3}{4}\right) (2x - 1) - \tfrac{9}{4} . $$
So the list is
$$ p_0 = x^3 - 3x + 1 , \quad p_1 = 3x^2 - 3 , \quad p_2 = 2x - 1 , \quad p_3 = \tfrac{9}{4} . $$
The list stops here, because the next remainder is $0$. We call it the *Sturm chain* of $p$.

For a number $a$ let $V(a)$ be the number of changes of sign in the list $p_0(a), p_1(a), p_2(a), p_3(a)$. We first remove the members with the value $0$, and then we count the neighbors with different signs.

::: example ex:rcfm-chain (Four values of the chain)
The table gives the values at four points.

| $a$ | $p_0(a)$ | $p_1(a)$ | $p_2(a)$ | $p_3(a)$ | $V(a)$ |
| --- | --- | --- | --- | --- | --- |
| $-2$ | $-1$ | $9$ | $-5$ | $9/4$ | $3$ |
| $0$ | $1$ | $-3$ | $-1$ | $9/4$ | $2$ |
| $1$ | $-1$ | $0$ | $1$ | $9/4$ | $1$ |
| $2$ | $3$ | $9$ | $3$ | $9/4$ | $0$ |

At $a = 1$ the value $0$ is removed, and the signs $-, +, +$ have one change. Sturm's theorem in Section 6.4 says: if $a < b$ and $p(a)$, $p(b)$ are not $0$, then $V(a) - V(b)$ is the number of different roots of $p$ in the interval $(a, b)$. The four points are not roots. So $p$ has exactly one root in each of the intervals $(-2, 0)$, $(0, 1)$ and $(1, 2)$, and no other root in $(-2, 2)$.
:::

For large $\lvert x \rvert$ the sign of each $p_i(x)$ is the sign of its leading term. For large positive $x$ the signs are $+, +, +, +$, so $V = 0$. For large negative $x$ they are $-, +, -, +$, so $V = 3$. Thus $p$ has three real roots in all, and we found an interval for each of them. We can check the first one: $p(-2) = -1 < 0 < 1 = p(0)$.

The method needs division with remainder and the signs of a few numbers. It does not need a picture, and it never approximates a root. It uses one fact of analysis: between two neighboring roots of a polynomial its sign does not change. Section 6.3 makes this fact an axiom.

## A quartic that is never negative

For which real numbers $a$ and $b$ do we have $x^4 + ax + b \geq 0$ for all real $x$? The question is a formula $\forall x \, (x^4 + ax + b \geq 0)$ with two free variables.

::: example ex:rcfm-quartic (The condition for a quartic)
For real $a$ and $b$, the following are equivalent.

1. $x^4 + ax + b \geq 0$ for all real $x$.
2. $b \geq 0$ and $256 b^3 \geq 27 a^4$.

We use calculus over $\mathbb{R}$. Let $q(x) = x^4 + ax + b$. Then $q'(x) = 4x^3 + a$ is strictly increasing, and it has exactly one root $x_0$, the real number with $4 x_0^3 = -a$. So $q$ decreases on $(-\infty, x_0]$ and increases on $[x_0, \infty)$, and its smallest value is
$$ q(x_0) = x_0 (x_0^3 + a) + b = \tfrac{3}{4} a x_0 + b . $$
The numbers $x_0$ and $a$ have opposite signs, so $\tfrac{3}{4} a x_0 = -\tfrac{3}{4} \lvert a \rvert \lvert x_0 \rvert$. Thus 1 holds if and only if $b \geq \tfrac{3}{4} \lvert a \rvert \lvert x_0 \rvert$. Both sides of this inequality are $\geq 0$ when it holds, and cubing keeps the order of numbers $\geq 0$. With $\lvert x_0 \rvert^3 = \lvert a \rvert / 4$ the cube of the right side is $\tfrac{27}{64} \lvert a \rvert^3 \cdot \tfrac{\lvert a \rvert}{4} = \tfrac{27}{256} a^4$. So 1 holds if and only if $b \geq 0$ and $b^3 \geq \tfrac{27}{256} a^4$.
:::

The number $256 b^3 - 27 a^4$ is the discriminant of $x^4 + ax + b$. On the boundary of the region the polynomial has a multiple root. For example $x^4 - 4x + 3 = (x - 1)^2 (x^2 + 2x + 3)$, and indeed $256 \cdot 3^3 = 27 \cdot 4^4$. @fig:rcfm-quartic shows the region.

::: figure fig:rcfm-quartic {fig=f8-rcfm-quartic width=0.62}
The points $(a, b)$ with $-4 \leq a \leq 4$ for which $x^4 + ax + b \geq 0$ for all real $x$. The boundary is the curve $256 b^3 = 27 a^4$ with $b \geq 0$. At the marked point $(-4, 3)$ the polynomial has the double root $1$. The region continues upward and to both sides outside the picture.
:::

The formula $\forall x \, (x^4 + ax + b \geq 0)$ has a quantifier. The condition in part 2 has none. We found it with derivatives and cube roots, which are not part of the language of ordered fields. Tarski's theorem in Section 6.6 says that such a condition exists for each formula, and its proof uses only algebra. Then the same condition works in each real closed field, and it can be found by a program.

::: check chk:rcfm-opening

1. Compute the Sturm chain of $x^2 - 2$, and count with it the roots in $(0, 2)$.
2. Is $x^4 - 3x + 1 \geq 0$ for all real $x$? Use @ex:rcfm-quartic, and then find a point where the polynomial is negative.
3. Compute $V(1/2)$ for the chain of @ex:rcfm-chain. Which of the intervals $(0, 1/2)$ and $(1/2, 1)$ contains the middle root?
:::
