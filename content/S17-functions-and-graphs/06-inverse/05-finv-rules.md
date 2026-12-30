---
title: "Rules for inverses"
---

Inverses follow a few rules, like the rules for the reciprocals of numbers. In this section we prove them with the test of @prop:finv-check, and we meet functions that are their own inverse.

## The inverse of the inverse

::: theorem thm:finv-double (The inverse of the inverse)
Let $f$ be one-to-one with the domain $A$ and the range $B$, and let $B$ also be the codomain of $f$. Then $f^{-1}$ is one-to-one with the range $A$, and $(f^{-1})^{-1} = f$.
:::

::: proof
Apply @prop:finv-check to the function $f^{-1}$, with the domain $B$ and the range $A$, and to the candidate $g = f$, with the domain $A$. By @prop:finv-cancel, $f(f^{-1}(y)) = y$ for every $y$ in $B$, and $f^{-1}(f(x)) = x$ for every $x$ in $A$. These are the two conditions of @prop:finv-check. So $f^{-1}$ is one-to-one, and its inverse is $f$.
:::

In the language of the machines: if we run the backward machine backwards, we get the original machine. In the language of graphs: two mirrors in the same line give back the original graph.

## The inverse of a composite

Put on socks, and then shoes. To undo this, take off the shoes first, and then the socks. The last step is undone first. The same holds for machines in a row.

::: theorem thm:finv-composite (The inverse of a composite)
Let $f$ be one-to-one with the domain $A$ and the range $B$, and let $g$ be one-to-one with the domain $B$ and the range $C$. Then $g \circ f$ is one-to-one with the domain $A$ and the range $C$, and
$$ (g \circ f)^{-1} = f^{-1} \circ g^{-1}. $$
:::

::: proof
The domain of $g \circ f$ is $A$, since every $f(x)$ lies in $B$, the domain of $g$. Every $z$ in $C$ is $g(y)$ for some $y$ in $B$, and this $y$ is $f(x)$ for some $x$ in $A$. So the range of $g \circ f$ is $C$. The function $h = f^{-1} \circ g^{-1}$ has the domain $C$. By @thm:fcomp-assoc and @prop:finv-cancel, for every $x$ in $A$,
$$ h\big((g \circ f)(x)\big) = f^{-1}\Big(g^{-1}\big(g(f(x))\big)\Big) = f^{-1}\big(f(x)\big) = x, $$
and for every $z$ in $C$,
$$ (g \circ f)\big(h(z)\big) = g\Big(f\big(f^{-1}(g^{-1}(z))\big)\Big) = g\big(g^{-1}(z)\big) = z. $$
By @prop:finv-check, $g \circ f$ is one-to-one and its inverse is $h$.
:::

@fig:finv-socks shows the two rows of machines. The forward row runs $f$ and then $g$. The backward row runs $g^{-1}$ and then $f^{-1}$.

::: figure fig:finv-socks {fig=s17-finv-socks width=1}
Above, the row $f$ then $g$ takes $x$ to $z = g(f(x))$. Below, the backward row $g^{-1}$ then $f^{-1}$ takes $z$ back to $x$. The machine that acts last in the forward row acts first in the backward row.
:::

::: example ex:finv-linear-rows (A linear function as a row)
The function $f(x) = 3x - 5$ is the row "multiply by 3, then subtract 5". By @thm:finv-composite, the inverse is the row "add 5, then divide by 3". So $f^{-1}(x) = \frac{x + 5}{3}$. In general, $ax + b$ with $a \ne 0$ is the row $m_a$ then $s_b$, in the notation of Chapter 5, and its inverse is the row $s_{-b}$ then $m_{1/a}$:
$$ (s_b \circ m_a)^{-1} = m_{1/a} \circ s_{-b}, \qquad \text{that is,} \qquad (ax + b) \text{ has the inverse } \frac{x - b}{a}. $$
:::

::: example ex:finv-moved (The inverse of a moved function)
Let $f$ be one-to-one, and let $g(x) = f(x - h) + k$. Find $g^{-1}$.

By @prop:fcomp-moves, $g = s_k \circ f \circ s_{-h}$. The inverse of $s_c$ is $s_{-c}$. By @thm:finv-composite, applied twice, $g^{-1} = s_h \circ f^{-1} \circ s_{-k}$, that is,
$$ g^{-1}(x) = f^{-1}(x - k) + h. $$
The graph of $g$ is the graph of $f$ moved $h$ to the right and $k$ up. The graph of $g^{-1}$ is the graph of $f^{-1}$ moved $k$ to the right and $h$ up. The mirror in $y = x$ swaps the two directions of the moves.
:::

## Functions that are their own inverse

Some machines undo themselves. The machine "change the sign" takes 5 to $-5$ and $-5$ back to 5.

::: proposition prop:finv-self (Self-inverse functions)
Let $f$ be a function with the domain $A$ such that $f(x)$ is in $A$ for every $x$ in $A$, and $f(f(x)) = x$ for every $x$ in $A$. Then $f$ is one-to-one, its range is $A$, and $f^{-1} = f$. Its graph is its own mirror image in the line $y = x$.
:::

::: proof
Every $x$ in $A$ equals $f(f(x))$, so it is a value of $f$. Since all values lie in $A$, the range of $f$ is $A$. Now apply @prop:finv-check with $B = A$ and $g = f$: both conditions say $f(f(x)) = x$. So $f$ is one-to-one and $f^{-1} = f$. The last sentence follows from @thm:finv-mirror.
:::

The functions $x \mapsto -x$, $x \mapsto c - x$ and $x \mapsto \frac1x$ for $x \ne 0$ are their own inverses. So is $f(x) = \frac{x + 1}{x - 1}$ for $x \ne 1$, which you met in Chapter 5. @fig:finv-self shows two such graphs. Each of them is symmetric about the line $y = x$.

::: figure fig:finv-self {fig=s17-finv-self width=1}
(a) The graph of $y = \frac1x$ and (b) the graph of $y = \frac{x + 1}{x - 1}$. Each graph is its own mirror image in the line $y = x$ (dotted), so each function is its own inverse.
:::

::: example ex:finv-self-check (A function that undoes itself)
Show that $f(x) = \frac{2x + 5}{x - 2}$ with $x \ne 2$ is its own inverse.

First, $f(x) \ne 2$: the equation $\frac{2x + 5}{x - 2} = 2$ gives $2x + 5 = 2x - 4$, which is false. So $f(x)$ lies in the domain. Then
$$ f(f(x)) = \frac{2 \cdot \frac{2x + 5}{x - 2} + 5}{\frac{2x + 5}{x - 2} - 2} = \frac{2(2x + 5) + 5(x - 2)}{(2x + 5) - 2(x - 2)} = \frac{9x}{9} = x. $$
In the middle step we multiplied the numerator and the denominator by $x - 2$. By @prop:finv-self, $f^{-1} = f$.
:::

::: pitfall pit:finv-composite-order (The order of the inverses)
The inverse of $g \circ f$ is $f^{-1} \circ g^{-1}$, not $g^{-1} \circ f^{-1}$. For $f(x) = x + 1$ and $g(x) = 2x$, we get $(g \circ f)(x) = 2x + 2$ with the inverse $\frac x2 - 1$. The correct row $f^{-1} \circ g^{-1}$ gives $\frac x2 - 1$. The wrong row $g^{-1} \circ f^{-1}$ gives $\frac{x - 1}{2}$, which differs at every $x$.
:::

::: check chk:finv-rules
1. Write $f(x) = \frac{x}{4} + 7$ as a row of two machines, and find $f^{-1}$ from the reversed row.
2. Let $f(x) = x^3$ and $g(x) = 2x - 1$. Find $(g \circ f)^{-1}$ and $(f \circ g)^{-1}$.
3. Show that $f(x) = 6 - x$ is its own inverse. Where does its graph meet the line $y = x$?
:::
