---
title: Extending maps
---

Maps from a closed set into an interval extend to the whole space. Maps into a circle need not extend. This section shows both facts and asks which targets behave like the interval.

In this chapter $X$ is a metrizable space and $A \subseteq X$ is a closed set. A metrizable space is paracompact and Hausdorff by Stone's theorem (@thm:metz-stone), so it is normal (@thm:metz-paracompact-normal). For a map $f \colon A \to Y$, a map $F \colon X \to Y$ with $F = f$ on $A$ is an extension of $f$.

## Intervals and cubes

By the Tietze theorem (@thm:ury-tietze) each map $f \colon A \to [-1, 1]$ has an extension $F \colon X \to [-1, 1]$. An affine change of variable gives the same for each closed interval $[a, b]$, and @thm:ury-tietze-unbounded gives it for maps into $\mathbb{R}$.

A map $f = (f_1, \dots, f_n)$ from $A$ into $\mathbb{R}^n$ is continuous exactly when each coordinate $f_i$ is continuous. So we extend each $f_i$ to $F_i$, and $F = (F_1, \dots, F_n)$ extends $f$. If each $f_i$ takes values in $[0, 1]$, then we choose each $F_i$ with values in $[0, 1]$. So each map into the cube $I^n = [0, 1]^n$ extends to $X$. @sec:anrs-examples does the same for the Hilbert cube.

## The circle

Let $X = D^2$, $A = S^1$ and let $f$ be the identity of $S^1$. An extension $F \colon D^2 \to S^1$ would be a retraction of $D^2$ onto $S^1$, and there is none (@cor:fgrp-no-retraction). But $f$ extends to the open set $U = D^2 \setminus \{ 0 \}$, by $F(x) = x / |x|$ (@fig:anrs-opening).

This is the general picture for the circle. Each map from a closed set into $S^1$ extends to some open set that contains the closed set (@sec:anrs-examples). It need not extend to the whole space.

## The question

These examples suggest two questions about a metrizable space $Y$.

1. Does each map $f \colon A \to Y$, from each closed set $A$ of each metrizable space $X$, extend to $X$?
2. Does each such map extend to some open set $U \supseteq A$ of $X$?

@sec:anrs-ar-ae shows that the answer to question 1 is yes exactly for the absolute retracts of @sec:anrs-definitions, and the answer to question 2 is yes exactly for the absolute neighbourhood retracts. Intervals and cubes satisfy 1, the circle satisfies 2 and not 1, and the Hawaiian earring of @sec:anrs-earring satisfies neither.

::: check chk:anrs-opening
1. Let $A = \{ -1, 1 \} \subseteq [-1, 1]$ and let $f \colon A \to \{ -1, 1 \}$ be the identity. Does $f$ extend to a map $[-1, 1] \to \{ -1, 1 \}$? Does it extend to an open set that contains $A$?
2. Let $f \colon A \to S^1$ be $f(a) = (\cos 2 \pi g(a), \sin 2 \pi g(a))$ for a map $g \colon A \to \mathbb{R}$. Why does $f$ extend to $X$?
3. Why does the proof for cubes need no new idea for the box $[0, 1] \times [-1, 2]$?
:::
