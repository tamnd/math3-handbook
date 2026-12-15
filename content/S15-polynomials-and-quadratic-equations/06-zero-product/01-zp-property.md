---
title: The zero-product property
---

A friend thinks of two numbers and tells you only their product. If the product is 12, you cannot say much about the numbers: they can be 3 and 4, or 2 and 6, or $-1$ and $-12$, or $\frac{1}{2}$ and 24, and so on without end. But if the product is 0, you know something for sure: at least one of the two numbers is 0. No other product gives so much information. This section proves the fact, and the rest of the chapter uses it to solve equations.

## Two factors

::: theorem thm:zp-zero-product (Zero-product property)
Let $a$ and $b$ be real numbers. Then $ab = 0$ exactly when $a = 0$ or $b = 0$.
:::

The theorem has two directions. If one factor is 0, then the product is 0. And if the product is 0, then one factor is 0. The first direction is the rule $0 \cdot b = 0$ from S10. The second direction is the new one, and it is the one that solves equations. We call the theorem the **zero-product property**.

::: proof
First let $a = 0$ or $b = 0$. Each number times 0 is 0, so $ab = 0$. (This rule comes from the distributive law: $0 \cdot b = (0 + 0)b = 0 \cdot b + 0 \cdot b$, and when we subtract $0 \cdot b$ from both sides, we get $0 = 0 \cdot b$.)

Now let $ab = 0$. If $a = 0$, there is nothing more to prove. So assume that $a \ne 0$. Then $a$ has a reciprocal $\frac{1}{a}$, with $\frac{1}{a} \cdot a = 1$, and we show that $b = 0$:

| Step | Reason |
| --- | --- |
| $b = 1 \cdot b$ | 1 times a number is the number |
| $= \left(\frac{1}{a} \cdot a\right) b$ | $\frac{1}{a} \cdot a = 1$, because $a \ne 0$ |
| $= \frac{1}{a} (ab)$ | the associative law of multiplication |
| $= \frac{1}{a} \cdot 0$ | $ab = 0$ by assumption |
| $= 0$ | a number times 0 is 0 |

So $a = 0$ or $b = 0$ in every case.
:::

The word "or" in the theorem allows both: when $ab = 0$, it can happen that $a$ and $b$ are both 0. In mathematics, "$P$ or $Q$" is true when $P$ is true, when $Q$ is true, and when both are true.

The proof shows where the theorem comes from: we can divide by each number other than 0. In some systems of numbers that you meet later, this fails, and so does the theorem. The Notes give an example from the arithmetic of a clock.

::: remark rem:zp-nonzero-product
The theorem has a second form, which Chapter 3 used for the degree of a product: if $a \ne 0$ and $b \ne 0$, then $ab \ne 0$. Indeed, if $ab$ were 0, the theorem would make $a$ or $b$ equal to 0. So a product of numbers other than 0 is never 0.
:::

## Solving equations with the property

In an equation, the numbers $a$ and $b$ of the theorem can be expressions in an unknown. Then the theorem turns one equation into two simpler ones.

::: example ex:zp-first
Solve $(x - 5)(x + 2) = 0$.

The left side is a product of the two numbers $x - 5$ and $x + 2$. By @thm:zp-zero-product, the product is 0 exactly when
$$ x - 5 = 0 \qquad \text{or} \qquad x + 2 = 0, $$
that is, when $x = 5$ or $x = -2$. So the solution set is $\{5, -2\}$.

Check: for $x = 5$ the product is $0 \cdot 7 = 0$, and for $x = -2$ it is $(-7) \cdot 0 = 0$.
:::

Note the word "exactly" in the theorem. It gives two things at once. Each number that we found is a solution, and there is no other solution: for each other $x$, both factors are different from 0, and so is their product. For example, at $x = 1$ the product is $(-4) \cdot 3 = -12$.

::: example ex:zp-second
Solve $(2x - 3)(x + 4) = 0$ and $x(x - 7) = 0$.

For the first equation, $2x - 3 = 0$ or $x + 4 = 0$. So $x = \frac{3}{2}$ or $x = -4$.

For the second equation, the two factors are $x$ and $x - 7$. So $x = 0$ or $x = 7$. The factor $x$ gives the solution 0; do not forget it.
:::

::: example ex:zp-same-factor
Solve $(x - 1)^2 = 0$.

The left side is $(x - 1)(x - 1)$, so $x - 1 = 0$ or $x - 1 = 0$. Both cases give $x = 1$. This equation has only one solution.
:::

::: example ex:zp-non-example
The property needs 0 on one side. The equation $(x - 5)(x + 2) = 18$ does not say that $x - 5 = 18$ or $x + 2 = 18$. From those we would get $x = 23$ or $x = 16$, and neither one works: $18 \cdot 25 = 450$ and $11 \cdot 18 = 198$. A product of two numbers can be 18 in many ways ($1 \cdot 18$, $2 \cdot 9$, $(-9) \cdot (-2)$ and so on), so the factors can be many pairs of numbers. Section 3 shows how to solve such an equation.
:::

The theorem has a picture. Think of $x$ and $y$ as the coordinates of a point in the plane. The points where $xy = 0$ are the points with $x = 0$ or $y = 0$, so they are the points of the two axes (@fig:zp-axes). Away from the axes, the product $xy$ is positive or negative, and never 0.

::: figure fig:zp-axes {fig=s15-zp-axes width=0.5}
The points $(x, y)$ with $xy = 0$ are the points of the two axes, in the accent colour. In each quadrant the product $xy$ has one sign, and it is never 0.
:::

## Three or more factors

A product of three numbers is $abc = (ab)c$. If it is 0, then by the theorem $ab = 0$ or $c = 0$, and if $ab = 0$, then $a = 0$ or $b = 0$. So we get a rule for three factors.

::: corollary cor:zp-three-factors (Zero product of three factors)
Let $a$, $b$ and $c$ be real numbers. Then $abc = 0$ exactly when $a = 0$ or $b = 0$ or $c = 0$.
:::

::: proof
We have $abc = (ab)c$. By @thm:zp-zero-product, applied to the two numbers $ab$ and $c$, this product is 0 exactly when $ab = 0$ or $c = 0$. Again by @thm:zp-zero-product, $ab = 0$ exactly when $a = 0$ or $b = 0$. Put together, $abc = 0$ exactly when $a = 0$ or $b = 0$ or $c = 0$.
:::

The same argument works for four factors, five factors and so on: a product of any count of real numbers is 0 exactly when at least one of the factors is 0. Section 5 uses this rule.

::: example ex:zp-three
Solve $x(x - 1)(3x + 2) = 0$. By @cor:zp-three-factors, $x = 0$ or $x - 1 = 0$ or $3x + 2 = 0$. So the solutions are $0$, $1$ and $-\frac{2}{3}$.
:::

::: pitfall pit:zp-only-zero (The property is only for 0)
From $ab = 0$ we may conclude that $a = 0$ or $b = 0$. From $ab = 1$, or $ab = 6$, we may conclude nothing of the kind. The number 0 is special because 0 times each number is 0. Before you use the property, check that one side of the equation is 0 and that the other side is a product.
:::

::: pitfall pit:zp-sum (A sum is not a product)
The equation $x^2 + 5x = 0$ is not yet in the form "product $= 0$": its left side is a sum of two terms. Factor first: $x(x + 5) = 0$. Only then use the property: $x = 0$ or $x = -5$.
:::

::: check chk:zp-property
1. Solve $(x + 3)(x - 8) = 0$ and $(4x - 1)(2x + 5) = 0$.
2. Solve $5x(x + 9) = 0$. Why does the factor 5 give no solution?
3. Solve $(x - 2)(x + 1)(x - 6) = 0$.
4. A friend says: "If $ab = 0$, then $a$ and $b$ are both 0." Give an example that shows the error.
:::
