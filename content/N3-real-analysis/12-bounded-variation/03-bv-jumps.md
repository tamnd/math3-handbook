---
title: Jumps and the Cantor function
---

An increasing function can increase in two ways: by jumps at single points, and continuously. This section separates the two parts. It then builds the Cantor function, which increases from $0$ to $1$ without any jump, but only on the Cantor set.

## The jumps of an increasing function

Let $f$ be increasing on $[a, b]$. By @prop:cont-monotone-one-sided it has one-sided limits $f(c^-)$ and $f(c^+)$ at each point $c$, with $f(c^-) \le f(c) \le f(c^+)$. We put $f(a^-) = f(a)$ and $f(b^+) = f(b)$. The jump of $f$ at $c$ is
$$ \sigma(c) = f(c^+) - f(c^-) \ge 0 , $$
and $f$ is continuous at $c$ exactly when $\sigma(c) = 0$. The jumps at distinct points cannot overlap: they fit inside the total increase.

::: lemma lem:bv-jump-sum (The jumps fit inside the increase)
Let $f$ be increasing on $[a, b]$, let $a \le x < y \le b$, and let $x < c_1 < \dots < c_k < y$. Then
$$ \big( f(x^+) - f(x) \big) + \sum_{j = 1}^{k} \sigma(c_j) + \big( f(y) - f(y^-) \big) \le f(y) - f(x) . $$
:::

::: proof
Choose points $x < w_0 < u_1 < c_1 < w_1 < u_2 < c_2 < \dots < c_k < w_k < u_{k+1} < y$. Since $f$ is increasing, $f(x^+) - f(x) \le f(w_0) - f(x)$, $\sigma(c_j) \le f(w_j) - f(u_j)$ and $f(y) - f(y^-) \le f(y) - f(u_{k+1})$. The intervals $[x, w_0]$, $[u_j, w_j]$ and $[u_{k+1}, y]$ do not overlap, so the increases of $f$ on them add up to at most $f(y) - f(x)$.
:::

With $x = a$ and $y = b$ the lemma shows that for each $m$ there are at most $m (f(b) - f(a))$ points with $\sigma(c) \ge 1/m$. So the points of discontinuity are countable, as N1 proved in @prop:monotone-discontinuities-countable, and the sum of all jumps is at most $f(b) - f(a)$.

::: definition def:bv-jump-function (Jump function)
Let $f$ be increasing on $[a, b]$. Its **jump function** is
$$ J(x) = \sum_{a \le c < x} \sigma(c) + \big( f(x) - f(x^-) \big) \qquad (a \le x \le b) , $$ {#eq:bv-jump-function}
where the sum runs over the countably many $c < x$ with $\sigma(c) > 0$.
:::

The sum has nonnegative terms, and by the lemma its partial sums are at most $f(b) - f(a)$, so it converges. The function $J$ collects the jumps of $f$ to the left of $x$, and the part of the jump at $x$ that $f$ has already made.

::: theorem thm:bv-jumps (Jumps and the continuous part)
Let $f$ be increasing on $[a, b]$, with the jump function $J$. Then $J$ is increasing, and the function $g = f - J$ is increasing and continuous. So each increasing function is the sum of its jump function and a continuous increasing function.
:::

::: proof
Let $a \le x < y \le b$. By @eq:bv-jump-function,
$$ J(y) - J(x) = \big( f(x^+) - f(x) \big) + \sum_{x < c < y} \sigma(c) + \big( f(y) - f(y^-) \big) . $$
So $J(y) \ge J(x)$, and by @lem:bv-jump-sum applied to finite parts of the sum, $J(y) - J(x) \le f(y) - f(x)$. This gives $g(y) \ge g(x)$. The same formula gives the upper bound
$$ 0 \le g(y) - g(x) \le f(y) - f(x) - \big( f(x^+) - f(x) \big) - \big( f(y) - f(y^-) \big) = f(y^-) - f(x^+) . $$
As $y$ decreases to $x$, the right side tends to $f(x^+) - f(x^+) = 0$, so $g$ is continuous from the right at $x$. As $x$ increases to $y$, it tends to $f(y^-) - f(y^-) = 0$, so $g$ is continuous from the left at $y$.
:::

With @thm:bv-jordan the same holds for each $f \in BV[a, b]$: it is the difference of two jump functions plus a continuous function of bounded variation.

::: example ex:bv-jumps (Jumps that accumulate)
Let $f(x) = x/2 + \sum 2^{-n}$ on $[0, 1]$, where the sum runs over the $n \ge 2$ with $1/n \le x$. It jumps by $2^{-n}$ at each point $1/n$ and is continuous elsewhere, also at $0$, since the jumps to the right of $0$ shrink. The jumps add up to $\frac12$, so $f(1) = 1$. Its jump function is the sum, and its continuous part is $g(x) = x/2$ (@fig:bv-jumps).
:::

::: figure fig:bv-jumps {fig=n3-bv-jumps width=0.8}
The increasing function $f$ of @ex:bv-jumps on $[0, 1]$ with jumps of size $2^{-n}$ at the points $\frac1n$, and its continuous part $g(x) = x/2$ (dashed). A filled dot marks the value at a jump and a hollow dot the left limit. The jumps crowd towards $0$, where $f$ is continuous.
:::

## The Cantor function

The Cantor set of @def:cpt-cantor-set is the intersection of the sets $C_n$ of @eq:cpt-cantor-step. We look for a function $c$ that is constant on each interval removed in the construction and increases from $0$ to $1$. On the middle third it should take the value $\frac12$, and on each of the outer thirds it should copy itself at half the height. This is a fixed point equation. On the set
$$ F = \{ g \in C[0, 1] : g(0) = 0, \ g(1) = 1 \} $$
define
$$ (Tg)(x) = \begin{cases} \frac12 g(3x) & 0 \le x \le \frac13 , \\ \frac12 & \frac13 \le x \le \frac23 , \\ \frac12 + \frac12 g(3x - 2) & \frac23 \le x \le 1 . \end{cases} $$ {#eq:bv-cantor-equation}
At $x = \frac13$ and $x = \frac23$ the cases agree, since $g(1) = 1$ and $g(0) = 0$. So $Tg$ is continuous, and $T$ maps $F$ to $F$.

::: proposition prop:bv-cantor-function (The Cantor function)
There is exactly one $c \in F$ with $Tc = c$. It has these properties.

1. The function $c$ is increasing and continuous, with $c(0) = 0$ and $c(1) = 1$.
2. It is constant on each interval of $[0, 1] \setminus C_n$, for each $n$.
3. For $x = \sum_{k \ge 1} a_k 3^{-k}$ with digits $a_k \in \{0, 2\}$, $c(x) = \sum_{k \ge 1} (a_k / 2) \, 2^{-k}$. So $c$ maps the Cantor set onto $[0, 1]$.
:::

::: proof
For $g, h \in F$ each case of @eq:bv-cantor-equation gives $|Tg(x) - Th(x)| \le \frac12 \lVert g - h \rVert_\infty$, so $T$ is a contraction with constant $\frac12$. The set $F$ is closed in the complete space $C[0, 1]$ (@cor:cmpl-continuous-functions), so @thm:cmap-banach gives exactly one fixed point $c$. The increasing functions in $F$ form a closed set, and $T$ maps it into itself. Indeed, $Tg$ increases from $0$ to $\frac12$ on the first third, stays at $\frac12$, and increases from $\frac12$ to $1$ on the last third. The iterates $T^k g_0$ of $g_0(x) = x$ stay in this set and converge to $c$, so $c$ is increasing. This proves part 1.

For part 2, $[0, 1] \setminus C_1 = (\frac13, \frac23)$, where $c = \frac12$. By @eq:cpt-cantor-step, each interval of $[0, 1] \setminus C_{n+1}$ other than $(\frac13, \frac23)$ has the form $\frac13 I$ or $\frac23 + \frac13 I$, for an interval $I$ of $[0, 1] \setminus C_n$. On $\frac13 I$ we have $c(x) = \frac12 c(3x)$ with $3x \in I$, which is constant by induction, and the same holds on $\frac23 + \frac13 I$.

For part 3, let $x = \sum a_k 3^{-k}$ with digits in $\{0, 2\}$, and let $x_m = \sum_{k \ge 1} a_{m+k} 3^{-k}$ be the number with the digits shifted by $m$ places. If $a_1 = 0$, then $x \le \frac13$ and $c(x) = \frac12 c(x_1)$. If $a_1 = 2$, then $x \ge \frac23$ and $c(x) = \frac12 + \frac12 c(x_1)$. In both cases $c(x) = \frac{a_1}{2} \cdot \frac12 + \frac12 c(x_1)$, and $m$ steps give
$$ c(x) = \sum_{k = 1}^{m} \frac{a_k}{2} \, 2^{-k} + 2^{-m} c(x_m) . $$
Since $0 \le c(x_m) \le 1$, the last term tends to $0$. Each number in $[0, 1]$ has a binary form $\sum b_k 2^{-k}$, and the digits $a_k = 2 b_k$ give a point of the Cantor set with $c(x) = \sum b_k 2^{-k}$.
:::

The function $c$ is the **Cantor function** (@fig:bv-cantor-function). It increases from $0$ to $1$, so $V_0^1(c) = 1$, and it has no jumps, so its jump function is $0$. Its derivative is $0$ on each removed interval, and the removed intervals have total length $\sum_{n \ge 0} 2^n / 3^{n+1} = 1$. So $c' = 0$ off a set that contains no interval and has length $0$, yet $c$ is not constant. The formula $c(x) = \int_0^x c'(t) \, dt$ of the fundamental theorem of calculus fails for $c$. Chapter 13 makes the words "length $0$" exact.

::: figure fig:bv-cantor-function {fig=n3-bv-cantor-function width=0.75}
The Cantor function $c$ on $[0, 1]$, with the value $\frac12$ on $[\frac13, \frac23]$, the values $\frac14$ and $\frac34$ on the next two removed intervals, and so on. The Cantor set $C_4$ of the fourth stage is drawn below the axis. The function rises only on the Cantor set.
:::

::: check chk:bv-jumps
1. Find the jumps and the jump function of $f(x) = \lfloor x \rfloor + x$ on $[0, 3]$.
2. Compute $c(\frac14)$ for the Cantor function. Hint: $\frac14 = \sum_{k \ge 1} 2 \cdot 3^{-2k}$.
3. Show that $c(1 - x) = 1 - c(x)$ for $x \in [0, 1]$.
:::
