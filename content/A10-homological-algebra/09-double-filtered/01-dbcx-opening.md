---
title: Rows first or columns first?
---

## One grid, two orders of work

Let $k$ be a field. The double complex $C$ of @fig:dbcx-opening has $12$ basis elements at the nine places $(p, q)$ with $0 \leq p, q \leq 2$:

| | $p = 0$ | $p = 1$ | $p = 2$ |
| --- | --- | --- | --- |
| $q = 2$ | $a$ | $v, h$ | $g$ |
| $q = 1$ | $x$ | $u, b, s$ | $t$ |
| $q = 0$ | $e$ | $y$ | $w$ |

The differentials that are not $0$ are
$$ \begin{aligned} d_I &\colon \ x \mapsto u, \quad y \mapsto w, \quad a \mapsto v, \quad s \mapsto t, \quad h \mapsto g , \\ d_{II} &\colon \ y \mapsto u, \quad b \mapsto v, \quad s \mapsto h, \quad t \mapsto g . \end{aligned} $$ {#eq:dbcx-nine}
We want the cohomology of $\operatorname{Tot}(C)$. The differential $D = d_I + (-1)^pd_{II}$ has two parts. We do one part first and repair the result afterwards, in two ways.

*Columns first.* Take the cohomology of $d_{II}$. The pairs $y, u$ and $b, v$ and $s, h$ and $t, g$ go away. Four classes are left, those of
$$ e \ \text{ at } (0, 0), \qquad x \ \text{ at } (0, 1), \qquad a \ \text{ at } (0, 2), \qquad w \ \text{ at } (2, 0) . $$
On them $d_I$ is $0$, since $d_Ix = u$ and $d_Ia = v$ have no class any more.

*Rows first.* Take the cohomology of $d_I$. Now the pairs $x, u$ and $y, w$ and $a, v$ and $s, t$ and $h, g$ go away. Two classes are left, those of $e$ at $(0, 0)$ and of $b$ at $(1, 1)$. On them $d_{II}$ is $0$.

So the two orders of work give different answers, with the dimensions $4$ and $2$. Both are second pages of spectral sequences, and a second page can still have differentials.

## What the total complex says

The first order of work has forgotten something. The element $x$ is not a cocycle of $D$, since $Dx = d_Ix + d_{II}x = u$. We correct it by $y$:
$$ D(x + y) = u + (w - u) = w . $$ {#eq:dbcx-correct}
So $w$ is a coboundary, and $x$ is not the start of a cocycle. The classes of $x$ and $w$ go away together. This is a differential $d_2$ from $(0, 1)$ to $(2, 0)$. In the grid it is a staircase: from $x$ right to $u$, down to $y$, and right to $w$.

Now both counts are $2$, but the places are different: $(0, 0)$ and $(0, 2)$ in one count, and $(0, 0)$ and $(1, 1)$ in the other. The cocycle behind them is the same one:
$$ D(a + b) = v - v = 0 . $$
It has the component $a$ in the column $0$ and the component $b$ in the column $1$. Reading by columns we see its first component from the left, $a$. Reading by rows we see the first one from below, $b$. Both have the total degree $2$.

::: example ex:dbcx-opening (The cohomology of the total complex)
The degrees $0, \dots, 4$ of $\operatorname{Tot}(C)$ have the dimensions $1, 2, 5, 3, 1$. The ranks of $D$ are $0, 2, 2, 1$. So the cohomology has the dimensions $1, 0, 1, 0, 0$. The classes of $e$ and of $a + b$ are a basis.
:::

So one complex has two spectral sequences with one limit. Often one of them gives the limit at once, and then the other one is a statement about its pages.

::: check chk:dbcx-opening
1. Check in @eq:dbcx-nine that the squares that start at $s$ and at $y$ commute.
2. Which basis elements would you remove from $C$ so that both orders of work give the same classes at the same places?
3. Replace $d_Iy = w$ by $d_Iy = 0$. What are the two counts, and what is the total cohomology now?
:::
