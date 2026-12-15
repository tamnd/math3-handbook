---
title: "Parabolas: the graph of $y = ax^2 + bx + c$"
---

A fountain shoots a jet of water straight up from a nozzle 0.5 m above the pool. A camera measures the height of a drop every 0.1 s:

| time $t$ (s) | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 |
|---|---|---|---|---|---|---|---|---|---|
| height $h$ (m) | 0.5 | 0.85 | 1.1 | 1.25 | 1.3 | 1.25 | 1.1 | 0.85 | 0.5 |

The heights rise, stop at 1.3 m, and fall again in the same steps (@fig:par-opening). The table is symmetric about $t = 0.4$. When does the drop reach the pool, at the height 0? The table stops too early to tell.

::: figure fig:par-opening {fig=s15-par-opening width=0.8}
The heights of the drop of water at the times $0, 0.1, \dots, 0.8$ s, and the curve $h = 0.5 + 4t - 5t^2$ through them. The highest point is $(0.4, 1.3)$. The curve goes on below the last point and reaches the height 0 near $t = 0.91$ s.
:::

The points lie on the curve $h = 0.5 + 4t - 5t^2$. Such a curve is a parabola, the graph of a quadratic polynomial. In this chapter we learn to read a parabola from its equation: which way it opens, where its highest or lowest point is, and where it meets the axes. At the end we find the equation of the fountain from three of its points, and we answer the question.

::: note {for=teachers}
Section 1 draws $y = x^2$ from a table, proves its symmetry and its growth, and names the parabola, its vertex and its axis. Section 2 moves the graph of $y = ax^2$ by $h$ to the right and by $k$ up, with a proof that follows each point. Section 3 joins this with the completed square of Chapter 7: every graph $y = ax^2 + bx + c$ is a moved copy of $y = ax^2$, with the vertex $\left(-\frac{b}{2a}, -\frac{D}{4a}\right)$. Section 4 gives a method for sketching, and Section 5 finds a parabola through three points. Let students plot $y = x^2$ by hand on squared paper once, with many points near the vertex. Typical errors are a vertex at $\frac{b}{2a}$ in place of $-\frac{b}{2a}$, a shift to the left for $(x - 3)^2$, and a pointed V in place of a round vertex.
:::

## Goals

After this chapter you can:

1. draw the graph of $y = ax^2$, and say how $a$ changes it;
2. read the vertex, the axis of symmetry and the direction from the vertex form $y = a(x - h)^2 + k$;
3. find the vertex and the intercepts of $y = ax^2 + bx + c$, and tell from $a$ and $D$ which of six pictures it is;
4. sketch a parabola from a few computed points and its symmetry;
5. find the equation of a parabola from its vertex and one point, or from three points.

## What you need

You need graphs of straight lines and points in the coordinate plane from earlier years. From Chapter 7 you need the completed square form $a(x - h)^2 + k$ (@prop:cs-general-form). From Chapter 8 you need the discriminant $D = b^2 - 4ac$ and the number of roots (@thm:qf-discriminant).
