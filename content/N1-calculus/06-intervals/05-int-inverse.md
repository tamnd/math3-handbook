---
title: Monotone functions and their inverses
---

The square root undoes the square: for $x \ge 0$, $\sqrt{x^2} = x$ and $(\sqrt x)^2 = x$. So $\sqrt{\phantom{x}}$ is the inverse of the function $x^2$ on $[0, \infty)$. Chapter 1 proved that $n$-th roots exist (@thm:reals-nth-root), and Chapter 5 proved that $\sqrt x$ is continuous with a computation (@ex:cont-sqrt). This section proves both facts for all $n$ at once, from two properties of $x^n$ on $[0, \infty)$: it is continuous, and it is strictly increasing.

::: definition def:strictly-monotone (Strictly monotone functions)
Let $f : D \to \mathbb{R}$. The function $f$ is **strictly increasing** on $D$ when $x < y$ implies $f(x) < f(y)$ for all $x, y \in D$, and **strictly decreasing** when $x < y$ implies $f(x) > f(y)$. It is strictly monotone when it is strictly increasing or strictly decreasing.
:::

::: lean def:strictly-monotone
:::

A strictly monotone function is injective: $x \ne y$ gives $f(x) \ne f(y)$. So it has an inverse $f^{-1}$, defined on the image $f(D)$ by $f^{-1}(v) = x$ when $f(x) = v$. On the graph, the inverse exchanges the two coordinates: the point $(a, f(a))$ of the graph of $f$ is the point $(f(a), a)$ of the graph of $f^{-1}$. @fig:int-inverse shows this mirror image in the line $y = x$.

::: figure fig:int-inverse {fig=n1-monotone-inverse width=0.6}
The function $f(x) = x^2$ on $[0, 1.5]$ and its inverse $\sqrt x$ on $[0, 2.25]$. The graph of the inverse is the mirror image of the graph of $f$ in the dashed line $y = x$. The point $(a, f(a))$, with $a = 1.2$, goes to the point $(f(a), a)$.
:::

For continuous functions on an interval the converse holds: an injective function is strictly monotone. Without continuity it fails. The function on $[0, 2]$ with $f(x) = x$ for $x \le 1$ and $f(x) = 5 - x$ for $x > 1$ is injective, since the values on $(1, 2]$ lie in $[3, 4)$, but it is not monotone.

::: proposition prop:int-injective-monotone (Continuous injective functions are monotone)
Let $f$ be continuous and injective on an interval $I$. Then $f$ is strictly monotone on $I$.
:::

::: proof
First, for any three points $x < y < z$ of $I$, the value $f(y)$ lies strictly between $f(x)$ and $f(z)$. Suppose instead that $f(y)$ is larger than both. Take $w$ with $\max(f(x), f(z)) < w < f(y)$. By @thm:intermediate-value there is an $s \in (x, y)$ with $f(s) = w$, and a $t \in (y, z)$ with $f(t) = w$. Then $s < t$ and $f(s) = f(t)$, against injectivity. If $f(y)$ is smaller than both, the argument is the same.

Now fix $a < b$ in $I$; then $f(a) \ne f(b)$. If $f(a) > f(b)$, replace $f$ by $-f$, so that $f(a) < f(b)$. For $x \in I$, the first step applied to the three points in their order gives: if $x < a$, then $f(x) < f(a)$; if $a < x < b$, then $f(a) < f(x)$; if $x > b$, then $f(x) > f(b) > f(a)$. Together with $f(b) > f(a)$ this shows: for $x \ne a$ in $I$, $f(x) < f(a)$ when $x < a$, and $f(x) > f(a)$ when $x > a$.

Let $x < y$ in $I$. If $x \le a \le y$, this gives $f(x) \le f(a) \le f(y)$, with at least one strict inequality. If $x < y < a$, the first step applied to $x < y < a$ puts $f(y)$ between $f(x)$ and $f(a)$, and $f(x) < f(a)$, so $f(x) < f(y)$. If $a < x < y$, it puts $f(x)$ between $f(a)$ and $f(y)$, and $f(a) < f(y)$, so $f(x) < f(y)$. So $f$ is strictly increasing.
:::

::: lean prop:int-injective-monotone
:::

The inverse of a continuous strictly increasing function on an interval is again continuous. A picture explains why: the graph of the inverse is a mirror image, and a mirror image of a graph without jumps has no jumps. A jump of $f^{-1}$ would be a vertical gap in its graph, so a horizontal gap in the graph of $f$, and by @cor:int-image-interval the image of $f$ has no gaps.

::: theorem thm:continuous-inverse (Continuity of the inverse)
Let $f$ be continuous and strictly increasing on an interval $I$, and let $J = f(I)$. Then $J$ is an interval, and the inverse $f^{-1} : J \to I$ is continuous and strictly increasing. The same holds with "decreasing" in place of "increasing".
:::

::: proof
$J$ is an interval by @cor:int-image-interval. Let $g = f^{-1}$. If $u < v$ in $J$ and $g(u) \ge g(v)$, then $u = f(g(u)) \ge f(g(v)) = v$, because $f$ is increasing; this is false, so $g$ is strictly increasing.

Let $v \in J$, $c = g(v)$ and $\varepsilon > 0$. Suppose first that $c$ is not an end of $I$. Choose $\eta$ with $0 < \eta \le \varepsilon$ and $c \pm \eta \in I$. Then $f(c - \eta) < v < f(c + \eta)$. Let $\delta$ be the smaller of $v - f(c - \eta)$ and $f(c + \eta) - v$. For $u \in J$ with $|u - v| < \delta$ we get $f(c - \eta) < u < f(c + \eta)$. Since $g$ is increasing, $c - \eta < g(u) < c + \eta$, so $|g(u) - g(v)| < \varepsilon$. If $c$ is the left end of $I$, then $v$ is the left end of $J$; use only $c + \eta$ and $\delta = f(c + \eta) - v$. The right end is the same. For a decreasing $f$, apply this to $-f$.
:::

::: lean thm:continuous-inverse
:::

::: example ex:int-roots-inverse (Roots and logarithms)
1. Let $n \ge 1$. The function $x^n$ is continuous and strictly increasing on $[0, \infty)$. Its image is $[0, \infty)$: for $y \ge 0$, put $b = \max(1, y)$; then $0^n \le y \le b \le b^n$, and @thm:intermediate-value gives an $x \in [0, b]$ with $x^n = y$. So the $n$-th root $\sqrt[n]{y}$ exists, which is a second proof of @thm:reals-nth-root, and by @thm:continuous-inverse it is continuous on $[0, \infty)$.
2. For odd $n$, $x^n$ is strictly increasing on all of $\mathbb{R}$, with image $\mathbb{R}$, so $\sqrt[n]{y}$ is defined and continuous on $\mathbb{R}$. For example $\sqrt[3]{-8} = -2$.
3. With $\exp$ from Chapter 16: $\exp$ is continuous and strictly increasing on $\mathbb{R}$, with image $(0, \infty)$. So its inverse $\ln$ is continuous on $(0, \infty)$. In the same way $\sin$ is strictly increasing on $[-\pi/2, \pi/2]$, and its inverse $\arcsin$ is continuous on $[-1, 1]$.
:::

The theorem needs an interval as the domain. Let $D = [0, 1) \cup [2, 3]$, and let $f(x) = x$ on $[0, 1)$ and $f(x) = x - 1$ on $[2, 3]$. Then $f$ is continuous and strictly increasing on $D$, and its image is the interval $[0, 2]$. The inverse sends $v < 1$ to $v$ and $v \ge 1$ to $v + 1$, so it jumps from values near 1 to 2 at $v = 1$, and it is not continuous there.

::: pitfall pit:int-inverse-notation
The inverse $f^{-1}$ is not the reciprocal $1/f$. For $f(x) = x^3$ on $\mathbb{R}$, $f^{-1}(8) = 2$, while $1/f(8) = 1/512$. Also, a function that is not injective has no inverse until its domain is cut down: $x^2$ on $\mathbb{R}$ takes the value 4 twice, and $\sqrt{\phantom{x}}$ is the inverse of $x^2$ on $[0, \infty)$ only.
:::

::: check chk:int-inverse
1. Prove that $f(x) = x^3 + x$ is strictly increasing on $\mathbb{R}$, and find its image. Why is $f^{-1}$ continuous?
2. Find $f^{-1}(2)$ and $f^{-1}(10)$ for this $f$.
3. Give a function on $[0, 1]$ that is strictly increasing but not continuous. Is its image an interval?
:::
