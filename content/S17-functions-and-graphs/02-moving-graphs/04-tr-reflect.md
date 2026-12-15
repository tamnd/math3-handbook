---
title: "Mirrors"
---

A stretch with the factor $a > 0$ keeps the graph on its side of the $x$-axis. A negative factor turns it over. Put a mirror along the $x$-axis: the image of a point above the axis lies below it, at the same distance. The factor $-1$ on the output does this. The factor $-1$ on the input puts the mirror along the $y$-axis.

## The mirror in the x-axis

The image of the point $(p, q)$ in the $x$-axis is $(p, -q)$. The segment from $(p, q)$ to $(p, -q)$ is vertical, and the $x$-axis cuts it in half.

::: theorem thm:tr-mirror-x (Mirror in the x-axis)
Let $f$ be a function and $g(x) = -f(x)$ on the domain of $f$. Then a point $(p, q)$ lies on the graph of $f$ exactly when the point $(p, -q)$ lies on the graph of $g$. So the graph of $g$ is the image of the graph of $f$ in the $x$-axis.
:::

::: proof
The domains are the same. For $p$ in the domain, $q = f(p)$ holds exactly when $-q = -f(p) = g(p)$.
:::

This move is the **reflection in the x-axis**. It keeps the domain. It changes the sign of every value, so the range of $-f$ is the set of the numbers $-y$ with $y$ in the range of $f$. The points on the $x$-axis do not move, so $f$ and $-f$ have the same roots. The two graphs meet only at these points, because $f(p) = -f(p)$ gives $f(p) = 0$.

::: example ex:tr-mirror-parabola
The graph of $y = -x^2$ is the image of the parabola $y = x^2$ in the $x$-axis. It opens downwards, and its range is $(-\infty, 0]$. In the same way $y = -\sqrt x$ is the lower half of the parabola $x = y^2$, with the range $(-\infty, 0]$ and the domain $[0, \infty)$.
:::

A negative factor $a$ is a stretch together with a mirror. For $a = -c$ with $c > 0$ we have $a f(x) = -(c f(x))$. So $y = -3x^2$ is the parabola $y = x^2$ pulled to three times its height and then reflected in the $x$-axis. S15 described these parabolas in @prop:par-ax2.

## The mirror in the y-axis

The image of the point $(p, q)$ in the $y$-axis is $(-p, q)$.

::: theorem thm:tr-mirror-y (Mirror in the y-axis)
Let $f$ be a function and $g(x) = f(-x)$ for every $x$ with $-x$ in the domain of $f$. Then a point $(p, q)$ lies on the graph of $f$ exactly when the point $(-p, q)$ lies on the graph of $g$. So the graph of $g$ is the image of the graph of $f$ in the $y$-axis.
:::

::: proof
Let $(p, q)$ be on the graph of $f$. The number $x = -p$ has $-x = p$ in the domain of $f$, and $g(-p) = f(p) = q$. So $(-p, q)$ is on the graph of $g$. Now let $(c, q)$ be on the graph of $g$, and put $p = -c$. Then $p$ is in the domain of $f$, and $q = g(c) = f(-c) = f(p)$. So $(p, q)$ is on the graph of $f$, and $(c, q) = (-p, q)$.
:::

This move is the **reflection in the y-axis**. It keeps the range, and it reflects the domain: $x$ is in the domain of $f(-x)$ exactly when $-x$ is in the domain of $f$. The points on the $y$-axis do not move.

::: example ex:tr-mirror-root
The function $\sqrt{-x}$ is defined when $-x \ge 0$, that is, for $x \le 0$. Its graph is the image of the graph of $\sqrt x$ in the $y$-axis. It starts at $(0, 0)$ and goes to the left. For example, at $x = -4$ we get $\sqrt{-(-4)} = \sqrt4 = 2$, the value of $\sqrt x$ at 4. The range stays $[0, \infty)$.
:::

::: example ex:tr-mirror-shape
@fig:tr-reflect shows the reflections of the function $f$ of @fig:tr-shape. The graph of $y = -f(x)$ passes through $(-3, -1)$, $(-1, -3)$, $(1, 0)$ and $(3, -2)$, and its range is $[-3, 0]$. The graph of $y = f(-x)$ passes through $(3, 1)$, $(1, 3)$, $(-1, 0)$ and $(-3, 2)$. Its domain is still $[-3, 3]$, because this interval is its own image in the $y$-axis.
:::

::: figure fig:tr-reflect {fig=s17-tr-reflect width=1}
The function $f$ (solid) and three images (dashed). (a) $y = -f(x)$, the image in the $x$-axis. (b) $y = f(-x)$, the image in the $y$-axis. (c) $y = -f(-x)$, the image under both mirrors: a half turn about the origin.
:::

## Both mirrors

The function $g(x) = -f(-x)$ uses both mirrors. By @thm:tr-mirror-y and @thm:tr-mirror-x, the point $(p, q)$ of the graph of $f$ goes first to $(-p, q)$ and then to $(-p, -q)$. The point $(-p, -q)$ is the image of $(p, q)$ under a half turn about the origin: the origin is the midpoint of the segment between them. So the graph of $y = -f(-x)$ is the graph of $f$ turned by half a turn about the origin. Panel (c) of @fig:tr-reflect shows it.

Some graphs are their own images. The parabola $y = x^2$ does not change under the mirror in the $y$-axis, because $(-x)^2 = x^2$. The graph of $y = x^3$ does not change under the half turn, because $-(-x)^3 = x^3$. Chapter 3 studies these two kinds of symmetry. It calls a function with $f(-x) = f(x)$ even, and a function with $f(-x) = -f(x)$ odd.

::: example ex:tr-mirror-cubic
Let $f(x) = x^3 - 3x + 4$. Then $f(-x) = -x^3 + 3x + 4$ and $-f(-x) = x^3 - 3x - 4$. So the half turn of the graph of $f$ about the origin is the graph of $y = x^3 - 3x - 4$. The two graphs are vertical shifts of the graph of $y = x^3 - 3x$, by 4 up and by 4 down.
:::

::: pitfall pit:tr-minus-placement (Where the minus sign goes)
The three functions $-x^2$, $(-x)^2$ and $-(-x)^2$ are $-x^2$, $x^2$ and $-x^2$. The minus sign in front acts on the output. The minus sign inside the brackets acts on the input. Without brackets, $-x^2$ means $-(x^2)$, because the power comes before the sign.
:::

::: check chk:tr-reflect
1. The point $(2, 5)$ lies on the graph of $f$. Which point lies on the graph of $y = -f(x)$, of $y = f(-x)$, and of $y = -f(-x)$?
2. Find the domain and the range of $y = -\sqrt{-x}$, and describe its graph with mirrors.
3. Let $f(x) = x^2 - 4x$. Write the formulas for $f(-x)$ and $-f(x)$, and give the vertex of each graph.
4. The domain of $f$ is $[1, 4]$. What is the domain of $y = f(-x)$?
:::
