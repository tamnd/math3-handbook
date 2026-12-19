---
title: "Complex dynamics: Julia sets and the Mandelbrot set"
---

Take a complex number $c$ and iterate the map $z \mapsto z^2 + c$ from $z = 0$. For $c = -1$ the orbit is $0, -1, 0, -1, \ldots$, and for $c = i$ it is $0, i, -1 + i, -i, -1 + i, \ldots$. Both stay bounded. For $c = -0.8 + 0.4i$ the orbit leaves the disc of radius $2$ at the seventh step and then runs off to infinity. The set of $c$ whose orbit stays bounded is the Mandelbrot set $M$, the dark shape on the left of @fig:jul-opening.

::: figure fig:jul-opening {fig=n10-jul-opening panels=1 width=1.0}
Left: the Mandelbrot set $M$ in the plane of $c$, drawn as the set of $c$ with $|f_c^{40}(0)| \le 2$, where $f_c(z) = z^2 + c$. Right: the filled Julia sets $K_c$ of the four marked parameters, at a smaller scale. 1: $c = -1$, the basilica. 2: the rabbit, $c \approx -0.1226 + 0.7449i$. 3: $c = i$, a tree with no interior. Its parameter lies on a filament of $M$ too thin for the grid. 4: $c = -0.8 + 0.4i$, outside $M$, where $K_c$ falls to dust.
:::

For each fixed $c$ the same question can be asked of every starting point $z$. The points with bounded orbits form the filled Julia set $K_c$, and its boundary is the Julia set $J_c$. On the right of @fig:jul-opening are four of these sets. The first three are connected, and their parameters lie in $M$. The fourth is a cloud of dust, and its parameter lies outside $M$. This is no accident. For every $c$, the set $K_c$ is connected when $c \in M$ and is a Cantor set when $c \notin M$. So $M$ is a map of the Julia sets: it records which of them hold together.

The chapter starts with the escape radius, which turns "bounded" into a test a computer can run. Two parameters, $c = 0$ and $c = -2$, have Julia sets we can find exactly: a circle and a segment, on which the map is the doubling map and the logistic map of earlier chapters. Then come attracting cycles and the properties of $J_c$, the Mandelbrot set, and the theorem that sorts Julia sets into connected sets and Cantor sets. The last section uses the normal families of complex analysis to prove what the earlier sections only state.

## Goals

After this chapter you can:

- reduce any quadratic polynomial to the form $z^2 + c$, and use the escape radius to decide when an orbit is unbounded;
- define $K_c$ and $J_c$, prove that they are compact, nonempty and completely invariant, and draw them by escape time and by inverse iteration;
- find $J_c$ exactly for $c = 0$ and $c = -2$, and relate the map on it to the doubling map and the logistic map;
- find the fixed points and the points of period $2$ of $z^2 + c$ with their multipliers, and show that repelling periodic points lie in $J_c$;
- define the escape rate, and find it exactly for $c = 0$ and $c = -2$;
- prove that $M$ lies in the disc of radius $2$, find the main cardioid and the disc of period $2$, and prove that $M \cap \mathbb{R} = [-2, \frac14]$;
- prove that for $|c| \ge 3$ the set $K_c$ is a Cantor set on which $z^2 + c$ is conjugate to the shift.

## Prerequisites

You need complex numbers, their modulus and the polar form, from A1, Chapter 8. From N2 and G1 you need compact sets (@thm:heine-borel), connected sets (@def:tcon-connected) and the boundary of a set (@def:tsp-boundary). From N3 you need the Cantor set (@def:cpt-cantor-set), nested compact sets (@cor:cpt-nested-compact), the mean value inequality (@thm:bder-mean-value) and the Chebyshev polynomials (@def:sw-chebyshev-polynomial). From this volume you need fixed points, periodic points and conjugacy (@def:orb-attracting-point, @def:orb-periodic-point, @def:orb-conjugacy), the doubling map (@prop:orb-doubling-periodic), the logistic family (@def:logi-logistic-map, @thm:logi-feigenbaum) and the shift (@def:symb-shift, @thm:symb-logistic). Complex analysis, as in N5, is used only in the last section.
