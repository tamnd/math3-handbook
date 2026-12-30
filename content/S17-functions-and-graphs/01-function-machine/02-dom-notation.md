---
title: "The notation $f(x)$"
---

The name $f(x)$ is short, and it carries much information. It names the function $f$, the input $x$ and the output together. In this section we learn to read it, to put numbers and expressions into it, and to avoid its most common misreading.

## Values

Let $f$ be a function and $a$ an element of its domain. The output $f(a)$ is the **value of a function** $f$ at $a$, or the value of $f$ at $a$ for short. We read $f(a)$ as "$f$ of $a$". The brackets do not mean a product: $f(a)$ is not $f$ times $a$.

::: example ex:dom-values
Let $f(x) = x^2 - 2x$ for all real $x$. Then
$$ f(3) = 9 - 6 = 3, \qquad f(-1) = 1 + 2 = 3, \qquad f(0) = 0, \qquad f\left(\tfrac12\right) = \tfrac14 - 1 = -\tfrac34. $$
The inputs 3 and $-1$ give the same value 3. In the graph of $f$ (@fig:dom-height), the value $f(a)$ is the height of the graph above the point $a$ of the $x$-axis. A negative value is a depth below the axis.
:::

::: figure fig:dom-height {fig=s17-dom-height width=0.8}
The graph of $f(x) = x^2 - 2x$. The value $f(3) = 3$ is the height of the graph above 3, and $f(-1) = 3$ is the height above $-1$. The value $f\left(\frac12\right) = -\frac34$ is a depth below the axis.
:::

The letter $x$ in the rule is only a place holder. The rules $f(x) = x^2 - 2x$, $f(t) = t^2 - 2t$ and $f(u) = u^2 - 2u$ describe one function. We can also write the rule with an empty box:
$$ f(\square) = \square^2 - 2\,\square. $$
To find a value, we put the same thing into every box.

## Expressions as inputs

The box can hold an expression, not only a number. Then the value is an expression too.

::: example ex:dom-substitute
Let $f(x) = x^2 - 2x$ again. Put the expression into every place of $x$, with brackets.

(a) $f(a + 1) = (a + 1)^2 - 2(a + 1) = a^2 + 2a + 1 - 2a - 2 = a^2 - 1$.

(b) $f(2x) = (2x)^2 - 2(2x) = 4x^2 - 4x$.

(c) $f(-x) = (-x)^2 - 2(-x) = x^2 + 2x$.

(d) $f(x + h) = (x + h)^2 - 2(x + h) = x^2 + 2xh + h^2 - 2x - 2h$.
:::

The brackets matter. Without them, $f(-x)$ could become $-x^2 - 2 \cdot -x$, which has the wrong first term. The square of $-x$ is $(-x)^2 = x^2$, not $-x^2$.

::: pitfall pit:dom-not-linear ($f(a + b)$ is not $f(a) + f(b)$)
For most functions, $f(a + b)$ is different from $f(a) + f(b)$. For $f(x) = x^2$ we get $f(1 + 2) = f(3) = 9$, but $f(1) + f(2) = 1 + 4 = 5$. In the same way $f(2x)$ is usually not $2f(x)$: here $f(2x) = 4x^2$. Do not move a function across a sum or a product. Put the whole input into the rule instead.
:::

Some functions do have the property. The next proposition finds all of them among the linear rules.

::: proposition prop:dom-additive (Linear rules that respect sums)
Let $m$ and $c$ be numbers, and let $f(x) = mx + c$ for all real $x$. Then the equation
$$ f(a + b) = f(a) + f(b) $$
holds for all real numbers $a$ and $b$ exactly when $c = 0$. When $c = 0$, also $f(ka) = k f(a)$ for all real $k$ and $a$.
:::

::: proof
For all $a$ and $b$,
$$ f(a + b) - f(a) - f(b) = m(a + b) + c - (ma + c) - (mb + c) = -c. $$
If $c = 0$, the difference is 0 for all $a$ and $b$, so the equation holds. If $c \ne 0$, the difference is $-c \ne 0$ for all $a$ and $b$, so the equation fails, for example for $a = b = 0$. Finally, if $c = 0$ then $f(ka) = mka = k(ma) = k f(a)$.
:::

So the function $x \mapsto 3x$ respects sums, and $x \mapsto 3x + 1$ does not: $f(0 + 0) = 1$, but $f(0) + f(0) = 2$.

## The change of a function

The expression $f(x + h) - f(x)$ is the change of the value when the input changes from $x$ to $x + h$. Divided by $h$, it gives the change for each unit of input.

::: example ex:dom-difference
Let $f(x) = x^2$ and $h \ne 0$. Then
$$ \frac{f(x + h) - f(x)}{h} = \frac{x^2 + 2xh + h^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h. $$
For $x = 1$ and $h = 2$ this is $4$. The points $(1, 1)$ and $(3, 9)$ lie on the graph, and the line through them has the slope $\frac{9 - 1}{3 - 1} = 4$ (@fig:dom-secant).
:::

::: figure fig:dom-secant {fig=s17-dom-secant width=0.8}
The graph of $y = x^2$ and the line through its points $(1, 1)$ and $(3, 9)$. The input changes by $h = 2$, the value changes by $8$, and the slope of the line is $\frac{8}{2} = 4 = 2 \cdot 1 + 2$.
:::

So the quotient is the slope of the line through two points of the graph. In S14, Chapter 2, the slope of a line was the same for every pair of points. For $y = x^2$ the slope $2x + h$ depends on the points: the graph is not a line. The calculus of N1 studies this quotient when $h$ comes close to 0.

## Solving $f(x) = c$

A value question goes from the input to the output. The reverse question goes from the output to the inputs: for which $x$ is $f(x) = c$?

::: example ex:dom-solve
Let $f(x) = x^2 - 2x$. Which inputs give the value 3? We solve $x^2 - 2x = 3$, that is, $x^2 - 2x - 3 = 0$, or $(x - 3)(x + 1) = 0$. The zero-product property of S15, Chapter 6, gives $x = 3$ or $x = -1$. This agrees with @ex:dom-values. Which inputs give $-2$? The equation $x^2 - 2x + 2 = 0$ has the discriminant $4 - 8 < 0$, so no input gives $-2$.
:::

The reverse question can have no answer, one answer or many answers. This is no fault: the definition of a function asks for one output for each input, not for one input for each output.

## Functions in words

A function does not need a formula. Its rule can be a sentence, if the sentence gives exactly one output for each input.

::: example ex:dom-divisors
For each positive integer $n$, let $d(n)$ be the number of the positive divisors of $n$. The divisors of 12 are 1, 2, 3, 4, 6 and 12, so $d(12) = 6$. Also $d(1) = 1$, $d(7) = 2$ and $d(9) = 3$. The domain is the set of the positive integers. The value $d(n) = 2$ means that $n$ is a prime number. No simple formula gives $d(n)$, but the sentence is a complete rule.
:::

::: example ex:dom-fare
A taxi charges 10 at the start and 2 for each kilometre or part of a kilometre. A ride of 3 km costs $10 + 2 \cdot 3 = 16$. A ride of 3.2 km counts as 4 started kilometres and costs 18. The fare is a function of the distance. Its rule is a sentence with the word "started". Chapter 4 writes such rules with the ceiling function.
:::

::: check chk:dom-notation
1. Let $g(x) = 3 - x^2$. Find $g(2)$, $g(-2)$, $g(0.5)$ and $g(a - 1)$.
2. For $f(x) = 2x + 5$, compare $f(1 + 4)$ with $f(1) + f(4)$. Explain the difference with @prop:dom-additive.
3. For $f(x) = 3x^2$ and $h \ne 0$, simplify $\frac{f(x + h) - f(x)}{h}$.
4. For $g(x) = 3 - x^2$, which inputs give the value $-6$? Which give the value 4?
:::
