---
title: What a double point forgets
---

## Two lines across a parabola

Let $k$ be a field and $c \in k$. The parabola $y = x^2$ has the ring of functions $k[x, y]/(y - x^2) \cong k[x]$, since we can write $x^2$ for $y$. The points on the line $y = c$ satisfy both equations, so the natural ring for them is
$$ k[x, y]/(y - x^2, \ y - c) \cong k[x]/(x^2 - c) . $$ {#eq:lrs-parabola}
Division by $x^2 - c$ leaves a remainder $a + bx$. So the classes of $1$ and $x$ are a basis, and the dimension is $2$ for each $k$ and each $c$.

::: example ex:lrs-parabola (Four intersections with a parabola)
1. *The line $y = 1$, with $1 + 1 \ne 0$ in $k$.* Here $x^2 - 1 = (x - 1)(x + 1)$ with two different factors. By the Chinese remainder theorem (@thm:rcrt-crt), $p \mapsto (p(1), p(-1))$ gives an isomorphism to $k \times k$. There are two points, and a function is a pair of values.
2. *The line $y = 0$.* The ring is $k[x]/(x^2)$. We write $\varepsilon$ for the class of $x$. Then $\varepsilon \ne 0$ and $\varepsilon^2 = 0$. There is one point.
3. *The line $y = 1$, with $1 + 1 = 0$ in $k$.* Now $x^2 - 1 = (x - 1)^2$, and with $u = x - 1$ the ring is $k[u]/(u^2)$. This line is tangent to the parabola, and indeed the derivative $2x$ is $0$ at every point.
4. *The line $y = -1$ over $k = \mathbb{R}$.* The ring is $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$. A picture shows a line that does not meet the parabola. But the ring is not $0$, and its dimension is still $2$.
:::

G7 keeps only the set of zeros, and $k$ is algebraically closed there. It sees two points in the first case and one point in the second and third, and it does not know the fourth. The ring holds the number $2$ in all cases.

## A function with the value zero everywhere

A polynomial $p$ is a function on the parabola. Its restriction to the double point is its class in $k[\varepsilon] = k[x]/(x^2)$, and by the expansion of $p$ in powers of $x$ this class is
$$ p(\varepsilon) = p(0) + p'(0) \, \varepsilon . $$ {#eq:lrs-derivative}
So the double point remembers the value at the origin and the derivative along the tangent line. The set $\{0\}$ remembers only the value.

What are the values of a function on the double point? A value in $k$ at a point is its image under a homomorphism of $k$-algebras to $k$. For $k[x]/(x^2 - 1)$ there are two of them, $x \mapsto 1$ and $x \mapsto -1$. For $k[\varepsilon]$ there is only $a + b\varepsilon \mapsto a$, since the image of $\varepsilon$ has the square $0$. So the function $\varepsilon$ has the value $0$ at the only point, and $\varepsilon \ne 0$.

::: pitfall pit:lrs-values (Values do not determine a function)
In G7 a regular function is $0$ when all its values are $0$. In this book a function is an element of a ring, and this can fail. To show that two functions are equal, compare their germs, not their values.
:::

## What we have to build

The double point is not a space with functions in the sense of G7 (@def:vspc-space). We need three things in its place.

- *A ring for each open set.* We build sheaves of rings from a basis (@sec:lrs-basis) and from the pieces of a cover (@sec:lrs-gluing), and we move them along maps (@sec:lrs-images). A space with such a sheaf is a ringed space (@sec:lrs-ringed).
- *A place for the values.* We ask that each stalk has exactly one maximal ideal (@sec:lrs-local). Then a function has a value at each point, in a field that can change with the point (@sec:lrs-values).
- *The right maps.* A map must respect the values. For functions that are not maps, this is a separate condition (@prop:lrs-vanish).

::: check chk:lrs-opening
1. Cut the curve $y = x^3$ with the line $y = 0$. What is the dimension of the ring over $k$, and what does the ring remember of a polynomial $p(x)$?
2. Let $1 + 1 \ne 0$ in $k$. Which element of $k[x]/(x^2 - 1)$ has the value $1$ at $x = 1$ and the value $0$ at $x = -1$?
3. Cut the parabola with the line $y = 2$ over $k = \mathbb{Q}$. Which ring do you get, and how many homomorphisms of $\mathbb{Q}$-algebras to $\mathbb{Q}$ does it have?
:::
