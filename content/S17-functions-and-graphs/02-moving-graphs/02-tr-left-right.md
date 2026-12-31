---
title: "Left and right"
---

A lamp switches on at noon, and its temperature follows a function $T(t)$, with $t$ in hours after noon. On the next day the lamp switches on at 3 p.m. instead. At 5 p.m. it has burned for 2 hours, so its temperature is $T(2)$. At time $t$ after noon it has burned for $t - 3$ hours, and its temperature is $T(t - 3)$. Every event of the first day happens 3 hours later. On the time axis the graph moves 3 to the right, although the formula subtracts 3. This section explains the sign.

## Changing the input before the machine

Let $h$ be a number, and let $g(x) = f(x - h)$. The machine $g$ first subtracts $h$ from the input and then runs $f$. So $g$ accepts $x$ exactly when $f$ accepts $x - h$. The domain of $g$ is the set of the numbers $a + h$ with $a$ in the domain of $f$.

::: theorem thm:tr-horizontal (Horizontal shift)
Let $f$ be a function, $h$ a number, and $g(x) = f(x - h)$ for every $x$ with $x - h$ in the domain of $f$. Then a point $(a, b)$ lies on the graph of $f$ exactly when the point $(a + h, b)$ lies on the graph of $g$. So the graph of $g$ is the graph of $f$ moved to the right by $h$ when $h > 0$, and to the left by $-h$ when $h < 0$.
:::

::: proof
Let $(a, b)$ be on the graph of $f$. Then $a$ is in the domain of $f$ and $b = f(a)$. The number $x = a + h$ has $x - h = a$ in the domain of $f$, so $x$ is in the domain of $g$, and $g(a + h) = f(a + h - h) = f(a) = b$. So $(a + h, b)$ is on the graph of $g$.

Now let $(c, b)$ be on the graph of $g$. Put $a = c - h$. Then $a$ is in the domain of $f$, and $b = g(c) = f(c - h) = f(a)$. So $(a, b)$ is on the graph of $f$, and $(c, b) = (a + h, b)$. Every point of the graph of $g$ arises in this way.
:::

This move is a **horizontal shift**. Each point moves along a horizontal line by the same distance $|h|$, so the shape does not change. The values of $g$ are the values of $f$, at other inputs. So the range stays the same, and the domain moves by $h$.

## Why the sign seems wrong

The proof gives the reason. The graph of $g$ must reach at $a + h$ the height that $f$ reaches at $a$. The input of $g$ must be $h$ larger to make the input of $f$ equal to $a$. So $g$ is late by $h$, and a late graph lies to the right. A good test is one point. Ask: "Where does $g$ do what $f$ does at 0?" The answer is where $x - h = 0$, at $x = h$.

::: example ex:tr-shape-right
@fig:tr-right shows the graph of $y = f(x - 2)$ for the function $f$ of @fig:tr-shape. The highest point $(-1, 3)$ of $f$ moves to $(1, 3)$, because $1 - 2 = -1$. The lowest point $(1, 0)$ moves to $(3, 0)$. The domain $[-3, 3]$ becomes $[-1, 5]$: the input $x$ is allowed when $-3 \le x - 2 \le 3$, that is, when $-1 \le x \le 5$. The range stays $[0, 3]$.
:::

::: figure fig:tr-right {fig=s17-tr-right width=0.8}
The graph of $f$ (solid) and of $y = f(x - 2)$ (dashed). Each point moves 2 units to the right. The domain $[-3, 3]$ becomes $[-1, 5]$, and the range $[0, 3]$ does not change.
:::

::: example ex:tr-sqrt-left
The function $g(x) = \sqrt{x + 2}$ is $f(x - h)$ for $f(x) = \sqrt x$ and $h = -2$, because $x + 2 = x - (-2)$. So its graph is the graph of $\sqrt x$ moved 2 to the left. The end point $(0, 0)$ moves to $(-2, 0)$. The domain $[0, \infty)$ becomes $[-2, \infty)$, which agrees with the condition $x + 2 \ge 0$.
:::

::: example ex:tr-reciprocal-right
The graph of $y = \frac{1}{x - 2}$ is the graph of $y = \frac1x$ moved 2 to the right. The function $\frac1x$ rejects only 0, so $\frac{1}{x - 2}$ rejects only $x = 2$. The graph of $\frac1x$ comes close to the $y$-axis $x = 0$. The moved graph comes close to the line $x = 2$. Chapter 11 calls such a line an asymptote.
:::

## Two shifts together

The vertex form $y = a(x - h)^2 + k$ of S15 uses both shifts. S15 proved that its graph is the graph of $y = ax^2$ moved by $h$ to the right and by $k$ up (@prop:par-vertex-form). The two theorems of this chapter now prove this for every function.

::: proposition prop:tr-shifts-commute (Two shifts)
Let $g(x) = f(x - h) + k$. A point $(a, b)$ lies on the graph of $f$ exactly when $(a + h, b + k)$ lies on the graph of $g$. The result is the same if we first shift up and then right, or first right and then up.
:::

::: proof
Put $u(x) = f(x - h)$. Then $g(x) = u(x) + k$. By @thm:tr-horizontal, $(a, b)$ is on the graph of $f$ exactly when $(a + h, b)$ is on the graph of $u$. By @thm:tr-vertical, this holds exactly when $(a + h, b + k)$ is on the graph of $g$. In the other order, put $w(x) = f(x) + k$. Then $g(x) = w(x - h)$, and the same two theorems give the same points.
:::

::: example ex:tr-delay
A cyclist rides at a constant speed of 6 m per second. Her position on the road, in metres from a bridge, $t$ seconds after noon is $d(t) = 6t$. A negative position is a point behind the bridge. Her friend rides at the same speed, but starts 3 seconds later and 10 m behind the bridge. The position of the friend at time $t$ is $6(t - 3) - 10 = 6t - 28$ for $t \ge 3$. Its graph is the graph of $d$ moved 3 to the right and 10 down. The two lines are parallel, so from $t = 3$ on the gap is always $6t - (6t - 28) = 28$ metres.
:::

::: pitfall pit:tr-inside-outside (Inside and outside)
The functions $f(x - 3)$ and $f(x) - 3$ are different. The first moves the graph 3 to the right, and the second moves it 3 down. For $f(x) = x^2$ and $x = 0$ we get $f(0 - 3) = 9$ and $f(0) - 3 = -3$. A change inside the brackets acts on the $x$-coordinate. A change outside acts on the $y$-coordinate.
:::

::: pitfall pit:tr-direction (The direction of a shift)
The graph of $f(x + 4)$ lies 4 units to the left of the graph of $f$, not to the right. Write $x + 4 = x - (-4)$, so $h = -4$. To test, find where the new input to $f$ is 0: $x + 4 = 0$ at $x = -4$.
:::

::: check chk:tr-left-right
1. The point $(5, 2)$ lies on the graph of $f$. Which point lies on the graph of $y = f(x + 3)$, and which on the graph of $y = f(x - 1) + 4$?
2. Describe the graph of $y = (x + 1)^2 - 5$ as a moved graph of $y = x^2$. Give its vertex and its range.
3. The domain of $f$ is $[0, 4]$. Find the domain of $g(x) = f(x - 2)$ and of $u(x) = f(x + 5)$.
4. The graph of $y = \sqrt{x}$ is moved 3 to the right and 1 down. Write the formula of the new graph, and its domain.
:::
