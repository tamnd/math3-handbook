---
title: Zeros and the identity theorem
---

A polynomial of degree $n$ has at most $n$ roots, so a polynomial that vanishes at infinitely many points is $0$. Holomorphic functions on a region obey a version of this rule: their zeros cannot pile up inside the region unless the function is $0$. So a holomorphic function on a region is fixed by its values on any set with a limit point there.

## The order of a zero

Let $f$ be holomorphic near $a$ with $f(a) = 0$. By @thm:cif-analytic, $f(z) = \sum_n a_n (z - a)^n$ on a disc about $a$. Either all the coefficients vanish, and $f = 0$ on the disc, or there is a first nonzero coefficient.

::: definition def:cif-order-of-zero (Order of a zero)
Let $f$ be holomorphic on an open set $U$, let $a \in U$, and suppose that $f$ is not identically $0$ on any disc about $a$. The **order of a zero** of $f$ at $a$ is the least $m \ge 0$ with $f^{(m)}(a) \neq 0$. A zero of order $1$ is a simple zero. We say that $f$ has a zero of order $m$ at $a$ when $m \ge 1$.
:::

::: lean def:cif-order-of-zero
:::

::: proposition prop:cif-factor (Factoring out a zero)
Let $f$ be holomorphic on $U$ with a zero of order $m$ at $a$. Then $f(z) = (z - a)^m g(z)$ with $g$ holomorphic on $U$ and $g(a) \neq 0$. There is a disc $D(a, r)$ on which $f$ has no zero except $a$.
:::

::: proof
Near $a$, $f(z) = \sum_{n \ge m} a_n (z - a)^n = (z - a)^m \sum_{k \ge 0} a_{m + k} (z - a)^k$ with $a_m \neq 0$. Put $g(z) = f(z)/(z - a)^m$ for $z \neq a$ and $g(a) = a_m$. Then $g$ is holomorphic on $U \setminus \{a\}$, and near $a$ it is the power series $\sum_k a_{m + k} (z - a)^k$, so it is holomorphic at $a$ as well. Since $g$ is continuous with $g(a) \neq 0$, it has no zero on some disc $D(a, r)$, and there $f(z) = 0$ only at $z = a$.
:::

::: lean prop:cif-factor
:::

For example, $\sin z$ has a simple zero at $0$, since $\sin' 0 = 1$, and $1 - \cos z = z^2/2 - z^4/24 + \dots$ has a zero of order $2$. The function $z^3 \sin z$ has a zero of order $4$ at $0$, since orders add under products.

## Isolated zeros

The local fact of @prop:cif-factor becomes a global one on a region.

::: proposition prop:cif-zeros-isolated (Zeros are isolated)
Let $U$ be a region and $f$ holomorphic on $U$, not identically $0$. Then each zero of $f$ has a finite order, and the set of zeros of $f$ has no limit point in $U$.
:::

::: proof
Let $A$ be the set of points $a \in U$ with $f^{(n)}(a) = 0$ for all $n \ge 0$. If $a \in A$, the Taylor series of $f$ about $a$ is $0$, so $f = 0$ on a disc about $a$, and the disc lies in $A$. So $A$ is open. If $a_k \in A$ and $a_k \to a \in U$, then $f^{(n)}(a) = \lim f^{(n)}(a_k) = 0$ for each $n$, since $f^{(n)}$ is continuous. So $A$ is closed in $U$. A region is connected (@def:mcon-connected), so $A$ is empty or all of $U$. It is not all of $U$, since $f$ is not identically $0$. So $A$ is empty, and each zero has a finite order.

If $c \in U$ were a limit point of zeros, then $f(c) = 0$ by continuity, and $c$ would be a zero of finite order. By @prop:cif-factor, it has a disc about it with no other zero, a contradiction.
:::

::: lean prop:cif-zeros-isolated
:::

So in each compact set $K \subseteq U$ a nonzero holomorphic function on a region has only finitely many zeros: infinitely many would have a limit point in $K$ by @thm:cpt-sequential-equivalence. The set of all zeros is countable, since $U$ is a countable union of compact sets.

## The identity theorem

::: theorem thm:cif-identity (Identity theorem)
Let $U$ be a region, and let $f$ and $g$ be holomorphic on $U$. If $f = g$ on a set $E \subseteq U$ that has a limit point in $U$, then $f = g$ on all of $U$.
:::

::: proof
The zeros of $f - g$ include $E$, so they have a limit point in $U$. By @prop:cif-zeros-isolated, $f - g$ is identically $0$.
:::

::: lean thm:cif-identity
:::

This is the **identity theorem**. A holomorphic function on a region is fixed by its values on a segment, on a small disc, or on a convergent sequence of distinct points with its limit in the region. In particular each function on $\mathbb{R}$ has at most one holomorphic extension to a region that contains $\mathbb{R}$, so $e^z$, $\sin z$ and $\cos z$ of Chapter 2 are the only possible extensions of the real functions.

::: example ex:cif-permanence (Identities carry over)
The identity $\sin^2 x + \cos^2 x = 1$ holds for real $x$. The entire function $\sin^2 z + \cos^2 z - 1$ vanishes on $\mathbb{R}$, which has limit points in $\mathbb{C}$, so it vanishes on $\mathbb{C}$. In two steps the same argument carries over the addition formula $\sin(x + y) = \sin x \cos y + \cos x \sin y$ of N1. First fix a real $y$, and compare both sides as entire functions of $x$. Then fix a complex $x$, and compare both sides as functions of $y$. Each identity between holomorphic functions that holds on a real interval holds on the whole region.
:::

The limit point must lie in $U$. @fig:cif-zeros shows the zeros of $\sin(1/z)$ on $\mathbb{C} \setminus \{0\}$. They are the points $1/(k\pi)$ for nonzero integers $k$, and they have the limit point $0$, which is not in the region. The function is not $0$, and the identity theorem is not violated.

::: figure fig:cif-zeros {fig=n5-cif-zeros width=1}
(a) The zeros $1/(k\pi)$ of $\sin(1/z)$ for $1 \le |k| \le 12$, which crowd towards the point $0$, drawn as a hole. (b) The graph of $\sin(1/x)$ for $0.03 \le x \le 0.4$, which crosses $0$ faster and faster as $x$ falls towards $0$.
:::

::: pitfall
The identity theorem needs a connected domain. On $U = \mathbb{D} \cup D(3, 1)$ the function equal to $0$ on $\mathbb{D}$ and $1$ on $D(3, 1)$ is holomorphic, and it agrees with the function $0$ on all of $\mathbb{D}$. It also fails for real analytic functions on open sets of $\mathbb{R}^2$ that are not holomorphic: $xy$ vanishes on both axes but is not $0$.
:::

::: check chk:cif-zeros
1. Find the order of the zero at $0$ of $z^2 (e^z - 1)$, of $\sin z - z$ and of $\cos(z^2) - 1$.
2. Is there a holomorphic function $f$ on $\mathbb{D}$ with $f(1/n) = (-1)^n / n$ for all $n \ge 2$?
3. Let $f$ be entire with $f(x) = x^3$ for $x \in [0, 1]$. Find $f(i)$.
:::
