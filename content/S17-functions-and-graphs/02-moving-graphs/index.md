---
title: "Moving graphs: shifts, stretches and reflections"
---

A ball is thrown up from the ground, and a second ball is thrown in the same way from a balcony 15 m high. The two graphs of the height have the same shape. The second graph is the first one moved 15 m up. Two cyclists ride at the same speed, and the second starts 3 seconds later and 10 m behind. The graph of her distance is the first graph moved 3 to the right and 10 down. @fig:tr-opening shows both pictures.

::: figure fig:tr-opening {fig=s17-tr-opening width=1}
(a) The height of a ball thrown from the ground (solid) and of a ball thrown in the same way from 15 m (dashed). (b) The distance of a cyclist (solid) and of a friend who starts 3 seconds later and 10 m behind (dashed). In each panel the second graph is a moved copy of the first.
:::

A small change in a formula often gives a simple move of the graph. Add a number to the output, and the graph moves up or down. Add a number to the input, and it moves left or right. Multiply the output or the input, and the graph is stretched or squeezed. Change a sign, and it is reflected in an axis. With these moves we can draw a new graph from a graph that we know. One picture of $y = x^2$ gives us the pictures of all parabolas, and one picture of $y = \frac1x$ gives us the pictures of many fractions.

The moves of the input have a surprise. The graph of $f(x - 3)$ moves 3 to the right, and the graph of $f(2x)$ becomes narrower. In this chapter we prove each rule, so that this surprise has a clear reason. We also learn the order of several moves.

::: note {for=teachers}
Section 1 proves the vertical shift and introduces the broken-line function $f$ that the whole chapter moves. Section 2 proves the horizontal shift; spend time on the reason for the sign, with the test "where does the new function do what $f$ does at 0?". Section 3 treats the two stretches and shows that for powers they agree. Section 4 treats the two mirrors and the half turn, which prepares the even and odd functions of Chapter 3. Section 5 proves one theorem for $a f(b(x - h)) + k$ and draws the order of the moves from it. The pitfall $f(2x - 6)$ read as a shift by 6 is the most common error of the chapter.
:::

## Goals

After this chapter you can:

1. draw the graphs of $f(x) + k$ and $f(x - h)$ from the graph of $f$, and explain the direction of each shift;
2. draw the graphs of $a f(x)$ and $f(bx)$, and find their domains and ranges;
3. draw the images of a graph in the $x$-axis and in the $y$-axis, and recognise the half turn $-f(-x)$;
4. describe the graph of $a f(b(x - h)) + k$ as moves of the graph of $f$, in the right order;
5. use these moves to draw parabolas, square roots and simple fractions quickly.

## What you need

From Chapter 1 you need the graph of a function (@def:dom-graph), the domain and the range, and interval notation. From S15 you need the vertex form of a parabola (@def:par-vertex-form) and its graph (@prop:par-vertex-form), the graph of $y = ax^2$ (@prop:par-ax2), and the square root. From S14, Chapter 3, you need the graph of $y = mx + b$.
