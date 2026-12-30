---
title: The largest compactification
---

A compactification adds points to a space to make it compact. Different compactifications add different points, and each of them lets a different set of bounded functions extend.

## Three compactifications of the interval

The open interval $(0, 1)$ is dense in three compact spaces of @fig:stch-opening. For each one we ask which bounded continuous functions $f \colon (0, 1) \to \mathbb{R}$ extend to it.

1. The circle $S^1$ with $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$. It adds one point, and it is the one-point compactification of $(0, 1)$ (@thm:tcpt-one-point). A function extends exactly when its limits at $0$ and at $1$ exist and are equal.
2. The interval $[0, 1]$. It adds two points. A function extends exactly when its limits at $0$ and at $1$ exist.
3. The closure $S$ of the curve $e(t) = (t, \sin(1/t))$ in the plane. It adds the segment $\{ 0 \} \times [-1, 1]$ and the point $(1, \sin 1)$. The function $\sin(1/t)$ has no limit at $0$, so it does not extend to $[0, 1]$. It does extend to $S$, since it is the second coordinate.

The curve $e$ is an embedding: its inverse is the first coordinate. So $(0, 1)$ is a dense subspace of $S$. Each step of the list keeps more functions than the one before. Projection to the first coordinate maps $S$ onto $[0, 1]$, and the map $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ maps $[0, 1]$ onto $S^1$. Both maps are the identity on $(0, 1)$. Section 3.2 makes this order exact.

No compact space in the list keeps all bounded functions. The function $\sin(1/(1 - t))$ extends to none of the three. The Stone-Čech compactification $\beta (0, 1)$ of G1 keeps them all (@def:tych-stone-cech).

## Two compactifications of the natural numbers

The discrete space $\mathbb{N}$ has the one-point compactification $\mathbb{N} \cup \{ \infty \}$, where the neighbourhoods of $\infty$ contain all but finitely many numbers. A bounded sequence $(a_n)$ extends to it exactly when it converges, with the value $\lim a_n$ at $\infty$.

G1 built $\beta \mathbb{N}$ as the space of all ultrafilters on $\mathbb{N}$, and each bounded sequence extends to it (@thm:tych-beta-n). Take $a_n = (-1)^n$. Its extension $\bar{a}$ is $1$ on the closure $\hat{E}$ of the even numbers $E$ and $-1$ on the closure of the odd numbers. These two closures are disjoint, open and closed, and each contains free ultrafilters. So the one point $\infty$ is split into many points, and $\bar{a}$ separates them.

## The plan of the chapter

G1 built $\beta X$ as the closure of $X$ in a cube $[0, 1]^J$ (@thm:tych-stone-cech). That proof gives no picture of the new points. Section 3.3 builds $\beta X$ again, and each new point is a maximal family of zero sets of $X$. From this model we read off the closures of sets in $\beta X$. Then we count the points of $\beta \mathbb{N}$, study the remainder of the half-line, and compute $\beta X$ for $X = [0, \omega_1)$.

The whole chapter uses the axiom of choice. Zorn's lemma gives the maximal families of Section 3.3, and the ultrafilter lemma gives the free ultrafilters of Section 3.5.

::: check chk:stch-opening
1. Show that $f(t) = \sin(1/t)$ on $(0, 1)$ has no continuous extension to $[0, 1]$.
2. Find a bounded continuous function on $(0, 1)$ that extends to $[0, 1]$ but not to the circle.
3. The sequence $a_n = (-1)^n$ extends to $\beta \mathbb{N}$. Why does it not extend to $\mathbb{N} \cup \{ \infty \}$?
:::
