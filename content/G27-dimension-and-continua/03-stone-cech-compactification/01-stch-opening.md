---
title: The largest compactification
---

A compactification adds points to a space to make it compact. Different compactifications add different points, and each lets a different set of bounded functions extend.

## Three compactifications of the interval

The open interval $(0, 1)$ is dense in the three compact spaces of @fig:stch-opening. For each we ask which bounded continuous functions $f \colon (0, 1) \to \mathbb{R}$ extend to it.

1. The circle $S^1$, with $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$. It adds one point, and it is the one-point compactification (@thm:tcpt-one-point). A function extends exactly when its limits at $0$ and at $1$ exist and are equal.
2. The interval $[0, 1]$. It adds two points. A function extends exactly when its limits at $0$ and at $1$ exist.
3. The closure $S$ of the curve $e(t) = (t, \sin(1/t))$ in the plane. It adds the segment $\{ 0 \} \times [-1, 1]$ and the point $(1, \sin 1)$. The function $\sin(1/t)$ has no limit at $0$, but it extends to $S$ as the second coordinate.

The curve $e$ is an embedding, with the first coordinate as inverse. The first coordinate maps $S$ onto $[0, 1]$, and $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ maps $[0, 1]$ onto $S^1$, both as the identity on $(0, 1)$. No space in the list keeps all bounded functions: $\sin(1/(1 - t))$ extends to none of them. The Stone-Čech compactification $\beta (0, 1)$ of G1 keeps them all (@def:tych-stone-cech).

## Two compactifications of the natural numbers

The discrete space $\mathbb{N}$ has the one-point compactification $\mathbb{N} \cup \{ \infty \}$. A bounded sequence $(a_n)$ extends to it exactly when it converges.

G1 built $\beta \mathbb{N}$ as the space of the ultrafilters on $\mathbb{N}$, and each bounded sequence extends to it (@thm:tych-beta-n). The extension of $a_n = (-1)^n$ is $1$ on the closure $\hat{E}$ of the even numbers $E$ and $-1$ on the closure of the odd numbers. These closures are disjoint and clopen, and each contains free ultrafilters, so the point $\infty$ is split.

G1 built $\beta X$ in a cube, which gives no picture of the new points. Section 3.3 builds it again, and each new point is a maximal family of zero sets. The chapter uses the axiom of choice throughout.

::: check chk:stch-opening
1. Show that $f(t) = \sin(1/t)$ on $(0, 1)$ has no continuous extension to $[0, 1]$.
2. Find a bounded continuous function on $(0, 1)$ that extends to $[0, 1]$ but not to the circle.
3. The sequence $a_n = (-1)^n$ extends to $\beta \mathbb{N}$. Why does it not extend to $\mathbb{N} \cup \{ \infty \}$?
:::
