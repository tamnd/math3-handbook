---
title: Uniform continuity and Lipschitz maps
---

In @def:mcont-continuous the number $\delta$ may depend on the point $x$. On $(0, 1]$ the function $1/x$ is continuous, and near $0$ it needs smaller and smaller $\delta$ for the same $\varepsilon$. Chapter 3 met the maps for which one $\delta$ serves at all points, and used them to extend maps to the completion (@thm:cmpl-extension). This section studies them.

::: definition def:mcont-uniformly-continuous (Uniformly continuous map)
A map $f \colon X \to Y$ is a **uniformly continuous map** when for each $\varepsilon > 0$ there is a $\delta > 0$ such that
$$ d_Y(f(x), f(y)) < \varepsilon \quad \text{for all } x, y \in X \text{ with } d_X(x, y) < \delta . $$
:::

::: lean def:mcont-uniformly-continuous
:::

The only change from continuity is the order of the words. Continuity says: for each $x$ and each $\varepsilon$ there is a $\delta$. Uniform continuity says: for each $\varepsilon$ there is a $\delta$ that works for all $x$. For real functions on an interval this is @def:uniformly-continuous of N1. A uniformly continuous map is continuous.

Two sequences show that a map is not uniformly continuous. If there are an $\varepsilon > 0$ and points $x_n, y_n$ with $d(x_n, y_n) \to 0$ and $d(f(x_n), f(y_n)) \ge \varepsilon$, then no $\delta$ serves this $\varepsilon$. On $(0, 1]$, the points $x_n = 1/n$ and $y_n = 1/(n + 1)$ show this for $1/x$, with $\varepsilon = 1$. On $\mathbb{R}$, the points $x_n = n$ and $y_n = n + 1/n$ show it for $x^2$ (@exr:mcont-square-not-uniform).

::: theorem thm:mcont-heine-cantor (Heine-Cantor theorem)
Let $K$ be a compact metric space. Each continuous map $f \colon K \to Y$ is uniformly continuous.
:::

::: proof
Suppose that $f$ is not uniformly continuous. Then some $\varepsilon > 0$ has no $\delta$, so for each $n$ there are points $x_n, y_n \in K$ with $d(x_n, y_n) < 1/n$ and $d(f(x_n), f(y_n)) \ge \varepsilon$. Since $K$ is sequentially compact (@thm:cpt-sequential-equivalence), a subsequence $x_{n_k}$ converges to a point $x \in K$. Then $d(y_{n_k}, x) \le d(y_{n_k}, x_{n_k}) + d(x_{n_k}, x) \to 0$, so $y_{n_k} \to x$ as well. By continuity at $x$, both $f(x_{n_k})$ and $f(y_{n_k})$ tend to $f(x)$. So $d(f(x_{n_k}), f(y_{n_k})) \to 0$, which contradicts $d(f(x_{n_k}), f(y_{n_k})) \ge \varepsilon$.
:::

::: lean thm:mcont-heine-cantor
:::

For $K = [a, b]$ this is the theorem of N1 (@thm:heine-cantor). @exr:mcont-heine-cantor-lebesgue gives a second proof with a Lebesgue number, closer to the proof of Heine of 1872.

## Lipschitz and Hölder maps

The simplest way to prove uniform continuity is an inequality between distances.

::: definition def:mcont-lipschitz (Lipschitz map)
A map $f \colon X \to Y$ is a **Lipschitz map** when there is a number $L \ge 0$ with
$$ d_Y(f(x), f(y)) \le L\, d_X(x, y) \quad \text{for all } x, y \in X . $$
Such an $L$ is a Lipschitz constant of $f$.
:::

::: lean def:mcont-lipschitz
:::

A Lipschitz map with the constant $L > 0$ is uniformly continuous, with $\delta = \varepsilon / L$. The examples of @sec:mcont-continuity are Lipschitz maps. The distance to a set has the constant $1$, and so does evaluation at a point of $C[a, b]$ with $d_\infty$. The integral has the constant $b - a$ for $d_\infty$ and $1$ for $d_1$. An isometry has the constant $1$. In N1, the theorem of Picard used a Lipschitz condition in one variable (@def:lipschitz).

For a differentiable function $f$ on an interval with $|f'(x)| \le L$ for all $x$, the mean value theorem (@thm:mean-value) gives $|f(x) - f(y)| = |f'(\xi)|\, |x - y| \le L |x - y|$. So $\sin$ is a Lipschitz function on $\mathbb{R}$ with the constant $1$, and $x^2$ is one on $[-R, R]$ with the constant $2R$. Conversely, a differentiable Lipschitz function has $|f'| \le L$, since each difference quotient has absolute value at most $L$.

Some functions are uniformly continuous without a Lipschitz constant. The square root on $[0, 1]$ is continuous on a compact set, so it is uniformly continuous by @thm:mcont-heine-cantor. It is not a Lipschitz function, since $\sqrt{x}/x = 1/\sqrt{x}$ is not bounded near $0$. It satisfies an inequality with a power of the distance instead.

::: definition def:mcont-holder (Hölder continuous map)
Let $0 < \alpha \le 1$. A map $f \colon X \to Y$ is **Hölder continuous** with exponent $\alpha$ when there is a number $C \ge 0$ with
$$ d_Y(f(x), f(y)) \le C\, d_X(x, y)^\alpha \quad \text{for all } x, y \in X . $$
:::

::: lean def:mcont-holder
:::

The exponent $1$ gives the Lipschitz maps. A Hölder continuous map is uniformly continuous, with $\delta = (\varepsilon/C)^{1/\alpha}$ when $C > 0$. The exponent is at most $1$ because larger exponents give nothing new on an interval: a function with $|f(x) - f(y)| \le C|x - y|^\alpha$ and $\alpha > 1$ has derivative $0$ at each point, so it is constant.

::: example ex:mcont-powers (The powers $x^\alpha$)
Let $0 < \alpha \le 1$. For $0 \le y \le x$,
$$ x^\alpha - y^\alpha \le (x - y)^\alpha . $$
To see this, put $s = y$ and $t = x - y$, and divide by $(s + t)^\alpha$. The claim becomes $1 \le u^\alpha + v^\alpha$ for $u = s/(s + t)$ and $v = t/(s + t)$, two numbers in $[0, 1]$ with $u + v = 1$. This holds since $u^\alpha \ge u$ and $v^\alpha \ge v$. So $x \mapsto x^\alpha$ is Hölder continuous on $[0, \infty)$ with exponent $\alpha$ and $C = 1$. On $[0, 1]$ it is not Hölder continuous with an exponent $\beta > \alpha$, since $x^\alpha / x^\beta$ is not bounded near $0$.
:::

@fig:mcont-holder shows three of these functions. The smaller the exponent, the steeper the graph near $0$.

::: figure fig:mcont-holder {fig=n3-mcont-holder width=0.5}
The graphs of $x$, $x^{1/2}$ and $x^{1/4}$ on $[0, 1]$. Each satisfies $|x^\alpha - y^\alpha| \le |x - y|^\alpha$ for its exponent $\alpha$. The smaller exponents allow a steeper rise at $0$.
:::

## The modulus of continuity

The constants $\delta$ of uniform continuity can be collected into one function. For each step $\delta$, take the largest change of $f$ over that step.

::: definition def:mcont-modulus (Modulus of continuity)
The **modulus of continuity** of a map $f \colon X \to Y$ is the function
$$ \omega_f(\delta) = \sup \{ d_Y(f(x), f(y)) : x, y \in X, \ d_X(x, y) \le \delta \} , \qquad \delta \ge 0 . $$
Its values lie in $[0, \infty]$.
:::

::: lean def:mcont-modulus
:::

The modulus does not decrease as $\delta$ grows, and $\omega_f(0) = 0$. It describes all the properties of this section at once.

::: proposition prop:mcont-modulus (Uniform continuity by the modulus)
Let $f \colon X \to Y$.

1. The map $f$ is uniformly continuous exactly when $\omega_f(\delta) \to 0$ as $\delta \to 0^+$.
2. The map $f$ is Hölder continuous with exponent $\alpha$ and constant $C$ exactly when $\omega_f(\delta) \le C \delta^\alpha$ for all $\delta \ge 0$. In particular, $f$ is Lipschitz with the constant $L$ exactly when $\omega_f(\delta) \le L \delta$.
:::

::: proof
1. Let $f$ be uniformly continuous and $\varepsilon > 0$. Choose $\delta$ as in @def:mcont-uniformly-continuous. For $\eta < \delta$, each pair with $d(x, y) \le \eta$ has $d(f(x), f(y)) < \varepsilon$, so $\omega_f(\eta) \le \varepsilon$. Conversely, let $\omega_f(\delta) \to 0$ and $\varepsilon > 0$. Choose $\delta$ with $\omega_f(\delta) < \varepsilon$. Then $d(x, y) < \delta$ gives $d(f(x), f(y)) \le \omega_f(\delta) < \varepsilon$.
2. If $\omega_f(\delta) \le C\delta^\alpha$, take $\delta = d(x, y)$. Conversely, if $d(f(x), f(y)) \le C d(x, y)^\alpha$, then each pair with $d(x, y) \le \delta$ has $d(f(x), f(y)) \le C\delta^\alpha$.
:::

::: lean prop:mcont-modulus
:::

::: example ex:mcont-sqrt-modulus (The modulus of the square root)
Let $f(x) = \sqrt{x}$ on $[0, 1]$, and let $0 \le \delta \le 1$. The difference $\sqrt{a + \delta} - \sqrt{a} = \delta / (\sqrt{a + \delta} + \sqrt{a})$ decreases as $a$ grows. So the largest change over a step of length at most $\delta$ occurs at $a = 0$, and
$$ \omega_f(\delta) = \sqrt{\delta} . $$
This tends to $0$, and it is at most $\delta^{1/2}$, but no bound $L\delta$ holds for small $\delta$. @fig:mcont-sqrt-modulus shows the two steps.
:::

::: figure fig:mcont-sqrt-modulus {fig=n3-mcont-sqrt-modulus width=0.6}
The graph of $\sqrt{x}$ on $[0, 1]$, with two steps of the same length $\delta = 0.16$. Over the step at $0$ the graph rises by $\sqrt{\delta} = 0.4$, the most for any step of this length. Over the step at $0.6$ it rises by about $0.097$.
:::

For $x^2$ on $[0, 1]$ the largest change over a step $\delta$ is at the right end, and $\omega(\delta) = 1 - (1 - \delta)^2 = 2\delta - \delta^2$. For $x^\alpha$ on $[0, 1]$ the largest change is at $0$, and $\omega(\delta) = \delta^\alpha$.

## The modulus from samples

In practice a function is often known only by its values at sample points $x_1 < x_2 < \dots < x_n$ of an interval. The modulus of the samples at a step $\delta$ is the largest $|y_i - y_j|$ over the pairs with $x_j - x_i \le \delta$, where $y_i = f(x_i)$. Checking all pairs takes time proportional to $n^2$. A window that slides along the samples does better.

::: algorithm alg:mcont-modulus (The modulus of sampled values)
1. given samples $(x_1, y_1), \dots, (x_n, y_n)$ with $x_1 < \dots < x_n$, and a step $\delta \ge 0$
2. set $\ell = 1$, $\omega = 0$, and let $Q_{\max}$ and $Q_{\min}$ be empty queues of indices
3. for $r = 1, 2, \dots, n$
4. | remove from the back of $Q_{\max}$ the indices $i$ with $y_i \le y_r$, then add $r$ at the back
5. | remove from the back of $Q_{\min}$ the indices $i$ with $y_i \ge y_r$, then add $r$ at the back
6. | while $x_r - x_\ell > \delta$, increase $\ell$ by $1$
7. | remove from the front of both queues the indices less than $\ell$
8. | set $\omega = \max(\omega, y_{\text{front of } Q_{\max}} - y_{\text{front of } Q_{\min}})$
9. return $\omega$
:::

At step $r$ the window holds the indices $\ell, \dots, r$, the samples within $\delta$ to the left of $x_r$. The queue $Q_{\max}$ holds indices of the window with decreasing values $y_i$. An index leaves it when a later index has a value at least as large, and such an index can never again be the largest in a window that contains the later one. So the front of $Q_{\max}$ is the index of the largest value in the window, and the front of $Q_{\min}$ that of the least value. Their difference is the largest change among the pairs that end at $r$. Each pair with $x_j - x_i \le \delta$ lies in the window of $r = j$, so the maximum over $r$ is the modulus.

Each index enters each queue once and leaves it at most once, and $\ell$ only grows. So the total work is proportional to $n$. The Go program of this chapter does the steps 4 to 8 as follows.

```go file=examples/N3/modulus/modulus.go region=window
for len(maxq) > 0 && ys[maxq[len(maxq)-1]] <= ys[r] {
    maxq = maxq[:len(maxq)-1] // r beats the last candidate for the maximum
}
maxq = append(maxq, r)
for len(minq) > 0 && ys[minq[len(minq)-1]] >= ys[r] {
    minq = minq[:len(minq)-1] // r beats the last candidate for the minimum
}
minq = append(minq, r)
for xs[r]-xs[lo] > delta {
    lo++ // the window keeps the samples within delta of xs[r]
}
for maxq[0] < lo {
    maxq = maxq[1:]
}
for minq[0] < lo {
    minq = minq[1:]
}
w = math.Max(w, ys[maxq[0]]-ys[minq[0]])
```

The tests of the package sample $\sqrt{x}$ at the $1025$ points $i/1024$ and recover $\omega(\delta) = \sqrt{\delta}$ at the steps $\delta = k/1024$ exactly. If $\omega(\delta) \approx C\delta^\alpha$, then $\log \omega(\delta) \approx \log C + \alpha \log \delta$. So the slope of a line fitted to the points $(\log \delta, \log \omega(\delta))$ estimates a Hölder exponent. For $x^{1/4}$, $x^{1/2}$ and $x$ the program finds the slopes $0.25$, $0.5$ and $1$. @exr:mcont-modulus-compute applies it to functions whose modulus is not a power.

::: check chk:mcont-uniform
1. Show that $f(x) = 1/x$ is uniformly continuous on $[1, \infty)$, and find a Lipschitz constant.
2. Find the modulus of continuity of $f(x) = |x|$ on $\mathbb{R}$ and of $f(x) = \sin x$ on $\mathbb{R}$, at a step $\delta \le \pi$.
3. Show that a uniformly continuous function $f \colon (0, 1) \to \mathbb{R}$ is bounded.
:::
