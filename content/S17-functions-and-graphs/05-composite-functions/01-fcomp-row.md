---
title: "Two machines in a row"
---

The machine of @fig:fcomp-opening has two parts. The first part $f$ adds 3, and the second part $g$ squares. The output of $f$ is the input of $g$. In this section we give this row of machines a name and a domain.

## The composition

::: definition def:fcomp-composition (Composition)
Let $f$ and $g$ be functions. The composition $g \circ f$ is the function with the rule
$$ (g \circ f)(x) = g\big(f(x)\big). $$
Its domain is the set of all $x$ in the domain of $f$ such that $f(x)$ is in the domain of $g$.
:::

We read $g \circ f$ as "$g$ after $f$". The function $g \circ f$ is a **composite function**, and the operation that makes it from $f$ and $g$ is **composition**. The function $f$ is the inner function, and $g$ is the outer function. The inner function acts first, although we write it on the right. This order comes from the formula $g(f(x))$: the input $x$ goes into $f$ first, and $f(x)$ goes into $g$.

The domain in the definition contains exactly the inputs for which both machines work. The number $x$ must go into $f$, and the output $f(x)$ must go into $g$. When $f$ and $g$ have the domain $\mathbb{R}$, the composite $g \circ f$ also has the domain $\mathbb{R}$.

::: example ex:fcomp-formulas (Composition from formulas)
Let $f(x) = x + 3$ and $g(x) = x^2$. Then
$$ (g \circ f)(x) = g(x + 3) = (x + 3)^2, \qquad (f \circ g)(x) = f(x^2) = x^2 + 3. $$
For $x = 2$, the first gives $25$ and the second gives $7$. To compute $g(x + 3)$, we put the whole expression $x + 3$ in place of the variable in the rule of $g$. The brackets around $x + 3$ are necessary.
:::

A rule such as $g(x) = x^2$ uses the letter $x$ as a place holder. The rule says "square the input", and the name of the input does not matter. So $g(u) = u^2$ and $g(t) = t^2$ describe the same function. When we compose, the place holder of $g$ receives the output of $f$.

## Composition from tables and arrows

A function on a finite set can be given by a table or by arrows. We compose such functions one input at a time.

::: example ex:fcomp-arrows (Composition with arrows)
Let $f$ and $g$ be functions on the set $\{1, 2, 3, 4\}$ with these values.

| $x$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $f(x)$ | 2 | 3 | 3 | 1 |
| $g(x)$ | 4 | 1 | 2 | 4 |

For $g \circ f$ we follow the arrow of $f$ and then the arrow of $g$, as in @fig:fcomp-arrows. So $(g \circ f)(1) = g(2) = 1$, $(g \circ f)(2) = g(3) = 2$, $(g \circ f)(3) = g(3) = 2$ and $(g \circ f)(4) = g(1) = 4$. In the other order, $(f \circ g)(1) = f(4) = 1$, $(f \circ g)(2) = f(1) = 2$, $(f \circ g)(3) = f(2) = 3$ and $(f \circ g)(4) = f(4) = 1$.
:::

::: figure fig:fcomp-arrows {fig=s17-fcomp-arrows width=0.8}
The arrows of $f$ (left) and of $g$ (right) on the set $\{1, 2, 3, 4\}$. To find $(g \circ f)(x)$, follow one arrow of $f$ and then one arrow of $g$.
:::

## Composition from graphs

When $f$ and $g$ are given by graphs, we read $f(x)$ from the graph of $f$. Then we look for this number on the $x$-axis of the graph of $g$, and read the value of $g$ there.

::: example ex:fcomp-read (Read a composition from graphs)
The graphs of $f$ and $g$ in @fig:fcomp-read are made of line segments. The graph of $f$ goes through $(0, 1)$, $(2, 3)$ and $(4, 2)$. The graph of $g$ goes through $(0, 4)$, $(2, 0)$ and $(4, 2)$.

For $(g \circ f)(0)$ we read $f(0) = 1$. On the segment of $g$ from $(0, 4)$ to $(2, 0)$ the slope is $-2$, so $g(1) = 2$. So $(g \circ f)(0) = 2$. In the same way, $(g \circ f)(4) = g(2) = 0$ and $(f \circ g)(2) = f(0) = 1$.
:::

::: figure fig:fcomp-read {fig=s17-fcomp-read width=1}
(a) The graph of $f$. (b) The graph of $g$. The dashed path reads $(g \circ f)(0)$: from $x = 0$ up to the graph of $f$ gives $f(0) = 1$, and from 1 on the axis of panel (b) to the graph of $g$ gives $g(1) = 2$.
:::

## The moves of Chapter 2 are compositions

The moves of Chapter 2 change a function with simple machines. Let $s_c(x) = x + c$ be the machine that adds $c$, and let $m_a(x) = ax$ be the machine that multiplies by $a$.

::: proposition prop:fcomp-moves (Moves as compositions)
Let $f$ be a function, and let $a$, $c$, $h$ and $k$ be numbers. For every $x$ where the right sides are defined:

1. $f(x) + k = (s_k \circ f)(x)$ and $a f(x) = (m_a \circ f)(x)$;
2. $f(x - h) = (f \circ s_{-h})(x)$ and $f(ax) = (f \circ m_a)(x)$.
:::

::: proof
By @def:fcomp-composition, $(s_k \circ f)(x) = s_k\big(f(x)\big) = f(x) + k$ and $(m_a \circ f)(x) = m_a\big(f(x)\big) = a f(x)$. In the same way, $(f \circ s_{-h})(x) = f\big(s_{-h}(x)\big) = f(x - h)$ and $(f \circ m_a)(x) = f(ax)$.
:::

So a move of the outputs puts a machine after $f$, on the left of $f$. A move of the inputs puts a machine before $f$, on the right of $f$. This explains a rule of Chapter 2. A move of the outputs acts on $y$ in the expected direction, because it acts after $f$. A move of the inputs acts on $x$ in the opposite direction: the machine $s_{-h}$ comes first, and the point that gives the old value $f(p)$ is now at $x = p + h$.

::: pitfall pit:fcomp-product (Composition is not multiplication)
The composite $g \circ f$ is not the product of $g$ and $f$. For $f(x) = x + 3$ and $g(x) = x^2$, the composite is $(g \circ f)(x) = (x + 3)^2$, but the product is $g(x) f(x) = x^2(x + 3)$. At $x = 1$ the first gives 16 and the second gives 4.
:::

::: check chk:fcomp-row
1. Let $f(x) = 2x - 5$ and $g(x) = x^2 + x$. Find $(g \circ f)(3)$, $(f \circ g)(3)$ and a formula for $g \circ f$.
2. Use the table of @ex:fcomp-arrows to find $(f \circ f)(x)$ and $(g \circ g)(x)$ for $x = 1, 2, 3, 4$.
3. Use @fig:fcomp-read to find $(g \circ f)(2)$ and $(f \circ g)(4)$.
4. Write $f(3x) - 1$ as a composition of $f$ with the machines $s_c$ and $m_a$.
:::
