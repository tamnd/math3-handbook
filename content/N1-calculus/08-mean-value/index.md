---
title: The mean value theorem
---

A car drives 150 kilometres in 2 hours, so its average speed is 75 kilometres per hour. Was there a moment at which the speedometer showed exactly 75? The answer is yes. If the speed was below 75 at all times, the car could not cover 150 kilometres in 2 hours, and the same holds if the speed was always above 75. The mean value theorem makes this argument exact. For a differentiable function $f$ on $[a, b]$, some point $c$ between $a$ and $b$ has a tangent line parallel to the chord from $(a, f(a))$ to $(b, f(b))$, as in @fig:mvt-slope.

::: figure fig:mvt-slope {fig=n1-mvt-slope width=0.8}
The graph of $\sqrt x$ on $[0, 4]$ and its chord from $(0, 0)$ to $(4, 2)$, with the slope $\tfrac12$. At $c = 1$ the derivative $1/(2\sqrt c)$ is also $\tfrac12$, so the tangent line at $(1, 1)$, drawn in colour, is parallel to the chord.
:::

Chapter 7 computed derivatives from functions. This chapter goes the other way: it draws conclusions about a function from its derivative. The tool is a chain of three results. Fermat's rule says that the tangent line is horizontal at a local maximum. Rolle's theorem uses it, with the extreme value theorem of Chapter 6, to find a horizontal tangent between two equal values. The mean value theorem tilts Rolle's picture. From it follow the facts that a function with the derivative 0 on an interval is constant, and that a function with a positive derivative increases. The chapter then proves Darboux's theorem, which says that a derivative cannot jump, and L'Hôpital's rule for limits of quotients. It ends with convex functions, Jensen's inequality, and the sketch of a graph from the signs of $f'$ and $f''$.

## Goals

After this chapter you can:

- find the largest and the smallest value of a differentiable function on a closed interval;
- state and prove Rolle's theorem and the mean value theorem, and use them to count roots and to prove inequalities;
- decide from the sign of $f'$ where a function increases, and compute limits of quotients with L'Hôpital's rule;
- decide from the sign of $f''$ where a function is convex, apply Jensen's inequality, and sketch the graph of a function from its derivatives.

## Prerequisites

You need the derivative and its rules from Chapter 7: @def:derivative, @def:differentiable-on, @thm:derivative-rules, @thm:chain-rule and @def:higher-derivative. From Chapter 6 you need the extreme value theorem (@thm:extreme-value), with maxima and minima as in @def:int-extremum, and the intermediate value theorem (@thm:intermediate-value). From Chapter 5 you need one-sided limits (@def:one-sided-limit) and limits at infinity (@def:limit-at-infinity). The fact that limits keep weak inequalities is @prop:limit-preserves-le from Chapter 2; with the sequential criterion (@thm:sequential-criterion) it holds for limits of functions too.
