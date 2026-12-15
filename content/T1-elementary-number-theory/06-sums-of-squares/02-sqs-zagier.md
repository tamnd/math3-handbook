---
title: Zagier's one-sentence proof
---

In 1990 Don Zagier published a proof of the two-square theorem in one sentence [@zagier1990]. It needs no square root of $-1$. It counts the solutions of an equation modulo 2, and it rests on a simple fact about maps of order two.

## Involutions and fixed points

A map $f$ from a finite set $S$ to itself is an involution if $f(f(s)) = s$ for all $s$. A point with $f(s) = s$ is a fixed point. The other points fall into pairs $\{s, f(s)\}$ with $f(s) \neq s$. So the number of fixed points has the same parity as $|S|$. In particular, if $|S|$ is odd, then every involution of $S$ has a fixed point.

## The windmill set

Fix a prime $p \equiv 1 \pmod 4$ and let
$$
S = \{ (x, y, z) : x, y, z \text{ positive integers}, \ x^2 + 4 y z = p \} .
$$
The set $S$ is finite, since $x, y, z < p$. It is not empty, since it contains $(1, 1, (p - 1)/4)$. The swap $(x, y, z) \mapsto (x, z, y)$ is an involution of $S$, and its fixed points have $y = z$, that is, $p = x^2 + (2y)^2$. So it is enough to show that $|S|$ is odd. For that, Zagier uses a second involution.

::: proposition prop:sqs-zagier-involution (Zagier's involution)
The map
$$
\iota(x, y, z) = \begin{cases} (x + 2z, \ z, \ y - x - z) & \text{if } x < y - z, \\ (2y - x, \ y, \ x - y + z) & \text{if } y - z < x < 2y, \\ (x - 2y, \ x - y + z, \ y) & \text{if } x > 2y \end{cases}
$$
is an involution of $S$ with exactly one fixed point, $(1, 1, (p - 1)/4)$.
:::

::: proof
First, the three cases cover $S$. If $x = y - z$, then $p = (y - z)^2 + 4yz = (y + z)^2$ is a square. If $x = 2y$, then $p = 4y(y + z)$ is even. Neither can happen for a prime $p \equiv 1 \pmod 4$.

Next, $\iota$ maps $S$ to $S$. In the first case, $(x + 2z)^2 + 4z(y - x - z) = x^2 + 4yz$, and the new coordinates are positive since $y - x - z > 0$. The other two cases are the same kind of check. A direct check of the three cases shows that $\iota(\iota(s)) = s$ (@exr:sqs-zagier).

Last, the fixed points. In the first case the new $x$ is larger, and in the third it is smaller, so a fixed point is in the second case, where $2y - x = x$ means $x = y$. Then $p = x^2 + 4xz = x(x + 4z)$. Since $p$ is prime and $x < x + 4z$, we get $x = 1$, so $y = 1$ and $z = (p - 1)/4$.
:::

Now the proof of @thm:sqs-two-squares-prime in one line. The involution $\iota$ has one fixed point, so $|S|$ is odd. Then the swap also has a fixed point, which gives $p = x^2 + (2y)^2$.

@fig:sqs-zagier-windmill shows why $S$ is called the windmill set. The number $x^2 + 4yz$ is the area of a square of side $x$ with four $y \times z$ rectangles around it, as the sails of a windmill. The map $\iota$ keeps the outline of the windmill and redraws the central square in it. Zagier notes that the proof is a simplification of an argument of Heath-Brown [@zagier1990].

::: figure fig:sqs-zagier-windmill {fig=t1-sqs-zagier-windmill width=0.95}
The three points of $S$ for $p = 13$, each drawn as a square of side $x$ (orange) with four $y \times z$ rectangles (blue). (a) The fixed point $(1, 1, 3)$. (b) and (c) The points $(1, 3, 1)$ and $(3, 1, 1)$ have the same outline, and $\iota$ exchanges them. The swap fixes $(3, 1, 1)$, which gives $13 = 3^2 + 2^2$.
:::

The proof shows that a solution exists, but it does not find one fast. Iterating the two involutions in turn does reach the fixed point of the swap, after at most $|S|$ steps.
