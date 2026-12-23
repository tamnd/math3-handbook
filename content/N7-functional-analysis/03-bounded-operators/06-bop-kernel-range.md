---
title: Kernels and ranges
---

Let $T \in B(X, Y)$. Its kernel $\ker T = \{ x \in X : T x = 0 \}$ is the preimage of the closed set $\{0\}$ under a continuous map, so it is a closed subspace of $X$. Its range $T(X)$ is a subspace of $Y$, but it need not be closed. In finite dimension every subspace is closed (@cor:nsp-finite-dim), so this question is new.

## The range of $V$

The range of $V$ is a space of functions with one more derivative than $L^2[0, 1]$.

::: proposition prop:bop-volterra-range (The range of $V$)
The operator $V$ on $L^2[0, 1]$ is one to one. Its range is
$$ R = \{ F : F \text{ is absolutely continuous on } [0, 1], \ F(0) = 0, \ F' \in L^2[0, 1] \} , $$
and $V^{-1} F = F'$ on $R$. The range is dense in $L^2[0, 1]$, and it is not closed.
:::

::: proof
Let $f \in L^2[0, 1]$, so $f \in L^1[0, 1]$, and let $F = V f$. By part 1 of @thm:ldiff-ftc, $F' = f$ almost everywhere. So $F$ satisfies part 2 of the same theorem, and it is absolutely continuous, with $F(0) = 0$ and $F' \in L^2$. In particular $V f = 0$ gives $f = 0$ almost everywhere, so $V$ is one to one. Conversely, let $F \in R$. By part 2 of @thm:ldiff-ftc, $F(x) = \int_0^x F' = V(F')(x)$.

For the density, let $u \in L^2[0, 1]$ and $\varepsilon > 0$. Extend $u$ by $0$ to $\mathbb{R}$. By @thm:lsp-dense there is a continuous $g$ with $\lVert u - g \rVert < \varepsilon$ on $[0, 1]$. A continuous function on $[0, 1]$ is a uniform limit of broken lines, so we may take $g$ to be a broken line. Then replace $g$ on $[0, \delta]$ by the segment from $(0, 0)$ to $(\delta, g(\delta))$. This changes $g$ by at most $2 \lVert g \rVert_\infty$ on a set of length $\delta$, so by at most $2 \lVert g \rVert_\infty \sqrt\delta$ in $L^2$. The new broken line is in $R$, and for a small $\delta$ it lies within $2 \varepsilon$ of $u$.

The constant $1$ is not in $R$. A continuous $F$ equal to $1$ almost everywhere is equal to $1$ everywhere, so $F(0) \ne 0$. A dense subspace that is closed is the whole space, so $R$ is not closed.
:::

::: lean prop:bop-volterra-range
:::

@fig:bop-range shows how functions of $R$ approach a function outside $R$. The step $u = \mathbb{1}_{[1/2, 1]}$ jumps at $\frac12$. The ramp $F_n$ is $0$ up to $\frac12$, rises linearly to $1$ at $\frac12 + \frac1n$, and stays $1$ after. Then $F_n = V f_n$ with $f_n = n \, \mathbb{1}_{[1/2, 1/2 + 1/n]}$, and $\lVert F_n - u \rVert^2 = \int_0^{1/n} (1 - n t)^2 \, dt = 1/(3n)$. So $F_n \to u$ in $L^2$, while $\lVert f_n \rVert = \sqrt{n} \to \infty$.

::: figure fig:bop-range {fig=n7-bop-range width=0.7}
The step $\mathbb{1}_{[1/2, 1]}$, which is not in the range of $V$, and the ramps $F_n$ of the range for $n = 4, 8, 16$. The ramps tend to the step in $L^2[0, 1]$, with $\lVert F_n - \mathbb{1}_{[1/2, 1]} \rVert = 1/\sqrt{3n}$.
:::

So the equation $V f = u$ has no solution for the step $u$, and it has solutions $f_n$ for the nearby $F_n$, with large norms. A small change in the data makes a large change in the solution. An equation of this kind is called ill posed, and integral equations of the first kind, $T f = g$ with an integral operator $T$, are often ill posed.

## Operators bounded below

The range of $M$ is dense for the same reason. If $u \in L^2[0, 1]$ is $0$ on $[0, \delta]$, then $u = M (u/x)$, with $|u/x| \le |u|/\delta$. Such $u$ are dense, since $\lVert u - u \, \mathbb{1}_{[\delta, 1]} \rVert \to 0$ as $\delta \to 0$. But $1$ is not in the range. So the range of $M$ is not closed. In both examples a sequence of unit vectors is mapped close to $0$. The next theorem shows that this is the only obstruction.

An operator $T \in B(X, Y)$ is bounded below if there is a $c > 0$ with $\lVert T x \rVert \ge c \lVert x \rVert$ for all $x \in X$. Then $T$ is one to one.

::: theorem thm:bop-closed-range (Bounded below gives a closed range)
Let $X$ be a Banach space, and let $T \in B(X, Y)$ be bounded below with the constant $c$. Then the range of $T$ is closed in $Y$, and $T$ is an invertible operator from $X$ onto its range, with $\lVert T^{-1} \rVert \le 1/c$.
:::

::: proof
Let $T x_n \to y$ in $Y$. Then $\lVert x_n - x_m \rVert \le c^{-1} \lVert T x_n - T x_m \rVert$, so $(x_n)$ is a Cauchy sequence in $X$. It converges to some $x$, and $T x = \lim T x_n = y$ by continuity. So $y$ is in the range. The inverse $T^{-1}$ on the range is linear, and $\lVert T^{-1} y \rVert \le c^{-1} \lVert y \rVert$ for $y = T x$.
:::

::: lean thm:bop-closed-range
:::

The right shift has $\lVert S x \rVert = \lVert x \rVert$, so it is bounded below with $c = 1$. Its range $\{ x : x_1 = 0 \}$ is closed. The operator $M$ is not bounded below. The functions $f_n = \sqrt{n} \, \mathbb{1}_{[0, 1/n]}$ have $\lVert f_n \rVert = 1$ and $\lVert M f_n \rVert^2 = n \int_0^{1/n} x^2 \, dx = 1/(3 n^2)$. Nor is $V$: for $f_n(x) = \sqrt2 \cos(n \pi x)$, $\lVert f_n \rVert = 1$ and $V f_n = \sqrt2 \sin(n \pi x)/(n \pi)$ has the norm $1/(n\pi)$.

The converse of @thm:bop-closed-range holds when $Y$ is a Banach space too. A one to one operator with a closed range is bounded below. The proof needs the open mapping theorem of Chapter 5. Without completeness the theorem fails: on $c_{00}$ with the norm of $\ell^2$, the map $x \mapsto x$ into $\ell^2$ keeps norms, and its range $c_{00}$ is not closed.

::: check chk:bop-kernel-range
1. Find the kernel and the range of the left shift $S^*$ on $\ell^2$. Are they closed?
2. Is $x^{1/2}$ in the range of $V$? Is $x^{3/4}$?
3. Is $M + I$ bounded below? Is $M - \frac12 I$?
:::
