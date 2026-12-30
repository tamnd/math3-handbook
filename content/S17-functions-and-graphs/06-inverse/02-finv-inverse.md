---
title: "The inverse function"
---

Let $f$ be one-to-one. Each output $y$ of $f$ comes from exactly one input $x$. The backward machine takes $y$ to this $x$. In this section we define it, prove the two rules that describe it, and learn to find its formula.

## The definition

::: definition def:finv-inverse (Inverse function)
Let $f$ be a one-to-one function with the domain $A$ and the range $B$. The inverse of $f$ is the function $f^{-1}$ with the domain $B$ such that, for each $y$ in $B$, $f^{-1}(y)$ is the number $x$ in $A$ with $f(x) = y$.
:::

The number $x$ in the definition exists, because $y$ is in the range of $f$. It is unique, because $f$ is one-to-one. So $f^{-1}$ is a function. We read $f^{-1}$ as "$f$ inverse". The **inverse** of $f$ swaps the roles of inputs and outputs:
$$ f^{-1}(y) = x \quad \text{exactly when} \quad f(x) = y, $$
for $x$ in $A$ and $y$ in $B$. So the domain of $f^{-1}$ is the range of $f$, and the range of $f^{-1}$ is the domain of $f$. When we speak of inverses, we take the range of each function as its codomain. So $f$ has the codomain $B$, and $f^{-1}$ has the codomain $A$. A function that is not one-to-one has no inverse: an output $y = f(x_1) = f(x_2)$ with $x_1 \ne x_2$ would need two values $f^{-1}(y)$.

For a function on a finite set, we reverse the arrows. @fig:finv-arrows shows a one-to-one function $f$ on $\{1, 2, 3, 4\}$ with $f(1) = 3$, $f(2) = 1$, $f(3) = 4$ and $f(4) = 2$. The reversed arrows give $f^{-1}(3) = 1$, $f^{-1}(1) = 2$, $f^{-1}(4) = 3$ and $f^{-1}(2) = 4$.

::: figure fig:finv-arrows {fig=s17-finv-arrows width=0.8}
(a) The arrows of a one-to-one function $f$. (b) The same arrows reversed give $f^{-1}$. (c) The function $g$ takes 1 and 3 to the same value 2, so reversed arrows would leave 2 with two arrows: $g$ has no inverse.
:::

## The cancel rules

The machine $f^{-1}$ undoes $f$, and $f$ undoes $f^{-1}$. In the language of Chapter 5, both composites are identity functions.

::: proposition prop:finv-cancel (The cancel rules)
Let $f$ be one-to-one with the domain $A$ and the range $B$. Then

1. $f^{-1}\big(f(x)\big) = x$ for every $x$ in $A$;
2. $f\big(f^{-1}(y)\big) = y$ for every $y$ in $B$.
:::

::: proof
1. Let $x$ be in $A$, and put $y = f(x)$. Then $y$ is in $B$, and $x$ is the number in $A$ with $f(x) = y$. By @def:finv-inverse, $f^{-1}(y) = x$.
2. Let $y$ be in $B$, and put $x = f^{-1}(y)$. By @def:finv-inverse, $x$ is in $A$ and $f(x) = y$.
:::

The cancel rules also tell us when a guess for $f^{-1}$ is right.

::: proposition prop:finv-check (A test for the inverse)
Let $f$ have the domain $A$ and the range $B$, and let $g$ be a function with the domain $B$. Suppose that $g(f(x)) = x$ for every $x$ in $A$, and $f(g(y)) = y$ for every $y$ in $B$. Then $f$ is one-to-one and $g = f^{-1}$.
:::

::: proof
Let $f(x_1) = f(x_2)$. Apply $g$ to both sides: $x_1 = g(f(x_1)) = g(f(x_2)) = x_2$. So $f$ is one-to-one, and $f^{-1}$ exists with the domain $B$. Let $y$ be in $B$, and put $x = g(y)$. Since $y$ is in the range of $f$, $y = f(a)$ for some $a$ in $A$. Then $x = g(f(a)) = a$, so $x$ is in $A$. Also $f(x) = f(g(y)) = y$. By @def:finv-inverse, $f^{-1}(y) = x = g(y)$.
:::

## Finding a formula

To find a formula for $f^{-1}$, we solve the equation $y = f(x)$ for $x$. Each step must be reversible, so that we find exactly one $x$ for each $y$ in the range. The result is $x = f^{-1}(y)$. Many books then rename the variable and write $f^{-1}(x)$, so that the input is again called $x$. The name of the input does not matter, as Chapter 5 explained.

::: example ex:finv-linear (A linear function)
Let $f(x) = 2x + 3$. Solve $y = 2x + 3$: $x = \frac{y - 3}{2}$. So $f^{-1}(y) = \frac{y - 3}{2}$, or $f^{-1}(x) = \frac{x - 3}{2}$. Check with @prop:finv-check: $f^{-1}(f(x)) = \frac{(2x + 3) - 3}{2} = x$ and $f(f^{-1}(x)) = 2 \cdot \frac{x - 3}{2} + 3 = x$.
:::

The tank of the chapter opening works in the same way. From $V = 200 + 15t$ we get $t = \frac{V - 200}{15}$. In the context, the domain of $f$ is the time while the pump runs, and the domain of $f^{-1}$ is the set of volumes that the tank reaches.

::: example ex:finv-fraction (A fraction)
Let $f(x) = \frac{x + 1}{x - 2}$ with $x \ne 2$. Find $f^{-1}$ with its domain.

Solve $y = \frac{x + 1}{x - 2}$ for $x$. Multiply by $x - 2$: $y(x - 2) = x + 1$, so $yx - 2y = x + 1$, and $x(y - 1) = 2y + 1$. For $y \ne 1$ we get $x = \frac{2y + 1}{y - 1}$. For $y = 1$ the equation becomes $0 = 3$, which has no solution. So the range of $f$ is all $y \ne 1$, each $y$ in it comes from exactly one $x$, and
$$ f^{-1}(x) = \frac{2x + 1}{x - 1}, \qquad x \ne 1. $$
Check: $f^{-1}(f(0)) = f^{-1}\left(-\frac12\right) = \frac{-1 + 1}{-\frac32} = 0$.
:::

This example shows a useful side result. To solve $y = f(x)$ for $x$ is also to find the range of $f$: the range is the set of $y$ for which a solution exists.

::: example ex:finv-cube-root (A cube)
Let $f(x) = x^3 + 1$. Solve $y = x^3 + 1$: $x^3 = y - 1$. By @prop:finv-cube, the cube takes each value once, and the number whose cube is $y - 1$ is the cube root $\sqrt[3]{y - 1}$. So $f^{-1}(x) = \sqrt[3]{x - 1}$, with the domain $\mathbb{R}$.
:::

::: pitfall pit:finv-reciprocal (The inverse is not the reciprocal)
The $-1$ in $f^{-1}$ is not an exponent of the value. For $f(x) = 2x$, the inverse is $f^{-1}(x) = \frac x2$, but the reciprocal is $\frac{1}{f(x)} = \frac{1}{2x}$. At $x = 4$ the first is 2 and the second is $\frac18$. The notation fits the iterates of Chapter 5 instead: $f^2 = f \circ f$, and $f^{-1}$ is the function that undoes one $f$. We write the reciprocal as $\frac{1}{f(x)}$ or $\big(f(x)\big)^{-1}$, with brackets.
:::

::: check chk:finv-inverse
1. Find the inverse of $f(x) = \frac{x - 4}{3}$, and check it with both cancel rules.
2. Find the inverse of $f(x) = \frac{3x}{x + 2}$ with $x \ne -2$, and the range of $f$.
3. Let $f$ be one-to-one with $f(2) = 7$ and $f(5) = -1$. Find $f^{-1}(7)$, $f^{-1}(-1)$ and $f\big(f^{-1}(7)\big)$.
:::
