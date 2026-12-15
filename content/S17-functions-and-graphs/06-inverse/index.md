---
title: "Inverse functions: a machine run backwards"
---

A tank contains 200 litres of water, and a pump adds 15 litres each minute. After $t$ minutes the tank holds $V = 200 + 15t$ litres. This is a machine: a time goes in, and a volume comes out. Often we need the other direction. When does the tank hold 500 litres? We solve $200 + 15t = 500$ and get $t = 20$. In general, $t = \frac{V - 200}{15}$. This is the same machine run backwards: a volume goes in, and a time comes out. @fig:finv-opening shows the machine and its backward machine.

::: figure fig:finv-opening {fig=s17-finv-opening width=1}
The machine $f$ takes a time $t$ in minutes to the volume $200 + 15t$ in litres. The backward machine $f^{-1}$ takes a volume $V$ to the time $\frac{V - 200}{15}$. The time 20 goes to 500, and 500 goes back to 20.
:::

Not every machine can run backwards. The machine "square the input" takes both 3 and $-3$ to 9. From the output 9 we cannot tell which input went in. In this chapter we find exactly which functions have a backward machine, the inverse function. We find its formula, and we see that its graph is the mirror image of the original graph in the line $y = x$. When a function has no inverse, we can often cut its domain so that the rest has one. This is how the square root arises from the square.

::: note {for=teachers}
Section 1 defines one-to-one functions, proves the horizontal line test, and shows that increasing and decreasing functions are one-to-one. Section 2 defines the inverse with its domain and range, proves the two cancel rules, and finds formulas by solving $y = f(x)$ for $x$. Section 3 proves that the graphs of $f$ and $f^{-1}$ are mirror images in $y = x$; the pitfall on where the two graphs meet is worth a class discussion. Section 4 restricts quadratics to one side of the vertex, which gives the square root and its relatives. Section 5 proves the rules for the inverse of an inverse and of a composite, and studies functions that are their own inverse. The notation $f^{-1}$ never means $\frac1f$; repeat this often.
:::

## Goals

After this chapter you can:

1. decide whether a function is one-to-one, with algebra and with the horizontal line test;
2. find the inverse of a function, with its domain and range, and check it by composition;
3. draw the graph of $f^{-1}$ from the graph of $f$ by the mirror in the line $y = x$;
4. restrict a function that is not one-to-one, such as a quadratic, and find the inverse of the restriction;
5. use the rules $(f^{-1})^{-1} = f$ and $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.

## What you need

From Chapter 1 you need domains and ranges (@def:dom-function, @def:dom-range), and the vertical line test (@thm:dom-vertical-line). From Chapter 5 you need the composition and the identity (@def:fcomp-composition, @thm:fcomp-assoc). From S15 you need the vertex form of a quadratic (@def:par-vertex-form) and the root of a square (@prop:surd-sqrt-square). From S14, Chapter 5 you need that two lines with slopes $m_1$ and $m_2$ are perpendicular when $m_1 m_2 = -1$.
