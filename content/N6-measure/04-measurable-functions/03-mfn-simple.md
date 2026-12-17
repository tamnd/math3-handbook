---
title: Simple functions
---

The staircases of @fig:mfn-opening take only finitely many values. Such functions are the bricks of the integral: Chapter 5 gives each of them an area, and then passes to the limit.

## Simple functions and their standard form

::: definition def:mfn-simple (Simple function)
A **simple function** on a measurable space $(X, \mathcal{A})$ is a measurable function $\varphi : X \to \mathbb{R}$ that takes only finitely many values. If $a_1, \dots, a_k$ are its distinct values and $A_i = \{\varphi = a_i\}$, then
$$ \varphi = \sum_{i=1}^k a_i \mathbf{1}_{A_i} , $$
where the sets $A_i$ are measurable, disjoint and cover $X$. This sum is the **standard form of a simple function**.
:::

The same function has many other forms. Take $\varphi = \mathbf{1}_{[0, 2]} + 2 \cdot \mathbf{1}_{[1, 3]}$ on $\mathbb{R}$. It is $1$ on $[0, 1)$, then $3$ on $[1, 2]$, then $2$ on $(2, 3]$, and $0$ elsewhere. So its standard form is
$$ \varphi = 0 \cdot \mathbf{1}_{(-\infty, 0) \cup (3, \infty)} + 1 \cdot \mathbf{1}_{[0, 1)} + 2 \cdot \mathbf{1}_{(2, 3]} + 3 \cdot \mathbf{1}_{[1, 2]} . $$
In general, a sum $\sum_{j=1}^m c_j \mathbf{1}_{E_j}$ with measurable $E_j$ is simple. It is measurable by @thm:mfn-operations, and its values are among the $2^m$ sums $\sum_{j \in J} c_j$ with $J \subseteq \{1, \dots, m\}$. Conversely each simple function has its standard form. Sums, products, maxima and minima of simple functions are simple.

A simple function need not be a step function. The indicator $\mathbf{1}_{\mathbb{Q}}$ of the rationals is simple, with standard form $1 \cdot \mathbf{1}_{\mathbb{Q}} + 0 \cdot \mathbf{1}_{\mathbb{R} \setminus \mathbb{Q}}$, but no step function on an interval is equal to it.

## The staircase approximation

For $y \in [0, \infty]$ and $n \ge 1$ let $s_n(y)$ be the largest multiple of $2^{-n}$ that is at most $y$, cut off at $n$:
$$ s_n(y) = \min\big(n, \ 2^{-n} \lfloor 2^n y \rfloor\big), \qquad s_n(\infty) = n . $$
For $y = 0.7$ this gives $s_1 = 0.5$, $s_2 = 0.5$ and $s_3 = 0.625$. For $y = 2.5$ it gives $s_1 = 1$, $s_2 = 2$ and $s_3 = 2.5$, where the cut at $n$ acts for $n = 1, 2$.

::: theorem thm:mfn-simple-approx (Approximation by simple functions)
Let $f : X \to [0, \infty]$ be measurable, and let $\varphi_n = s_n \circ f$. Then each $\varphi_n$ is simple, and
$$ 0 \le \varphi_1 \le \varphi_2 \le \dots \le f , \qquad \varphi_n(x) \to f(x) \text{ for each } x . $$
On each set where $f \le M$ for a real $M$, the convergence is uniform.
:::

::: proof
The function $s_n$ takes the values $k 2^{-n}$ for $0 \le k \le n 2^n$. It is increasing, so it is Borel measurable by @prop:mfn-continuous-borel, and $\varphi_n$ is simple by @prop:mfn-composition. Explicitly,
$$ \varphi_n = \sum_{k=0}^{n 2^n - 1} \frac{k}{2^n} \mathbf{1}_{\{k 2^{-n} \le f < (k + 1) 2^{-n}\}} + n \mathbf{1}_{\{f \ge n\}} . $$

The sequence increases. For a real $a$ we have $2 \lfloor a \rfloor \le \lfloor 2a \rfloor$, since $2 \lfloor a \rfloor$ is an integer at most $2a$. With $a = 2^n y$ this gives $2^{-n} \lfloor 2^n y \rfloor \le 2^{-n-1} \lfloor 2^{n+1} y \rfloor$. Also $n \le n + 1$, so $s_n(y) \le s_{n+1}(y)$. By its choice, $s_n(y) \le y$.

At a point with $f(x) < n$ the cut does not act, and $0 \le f(x) - \varphi_n(x) < 2^{-n}$. If $f(x) < \infty$, this holds for all $n > f(x)$, so $\varphi_n(x) \to f(x)$. If $f(x) = \infty$, then $\varphi_n(x) = n \to \infty$. On a set where $f \le M$, for all $n > M$ the error is below $2^{-n}$ at each point at once.
:::

@fig:mfn-staircase shows the proof at work for one $n$. The range is cut into slabs, and $\varphi_n$ is constant on the preimage of each slab.

::: figure fig:mfn-staircase {fig=n6-mfn-staircase width=0.95}
The function $f(x) = 1 + \sin(3x)/2 + x/4$ on $[0, 3]$ with the slabs $[k/4, (k+1)/4)$ of height $2^{-2}$. Under the axis, the set where $\varphi_2 = k/4$ is drawn for $k = 3, 4, \dots, 8$. The set $\{\varphi_2 = 5/4\}$ has three pieces.
:::

For a real measurable $f$, apply the theorem to $f^+$ and $f^-$. The differences $\varphi_n^+ - \varphi_n^-$ are simple, converge to $f$ at each point, and satisfy $|\varphi_n^+ - \varphi_n^-| \le |f|$. So every measurable function is a pointwise limit of simple functions, and every bounded one is a uniform limit.

## Computing the staircase

The function `Stair` of the package `examples/N6/simple` computes $s_n(y)$. The package samples a function at the midpoints of $M$ equal cells of $[0, 1]$, and checks the two claims of @thm:mfn-simple-approx there.

::: algorithm alg:mfn-staircase (The staircases of a function on a grid)
1. given $f \ge 0$ at the points $x_1, \dots, x_M$, and a largest step $N$
2. for $n = 1, \dots, N$
3. | at each point put $\varphi_n(x_i) = \min(n, 2^{-n} \lfloor 2^n f(x_i) \rfloor)$
4. | check $\varphi_{n-1}(x_i) \le \varphi_n(x_i) \le f(x_i)$, with $\varphi_0 = 0$
5. | where $f(x_i) < n$, check $f(x_i) - \varphi_n(x_i) \le 2^{-n}$
:::

Step 3 is

```go file=examples/N6/simple/simple.go region=stair
if y >= float64(n) {
    return float64(n)
}
step := math.Ldexp(1, -n) // 2^-n
return step * math.Floor(y/step)
```

The tests run the checks for $\sqrt{x}$, $1/x$, $1 + \sin(20 x)$ and $\lfloor 3x \rfloor$ with $M = 1000$ and $N = 12$. For $f(x) = 1/x$ they also find the measure of the set where $f - \varphi_n > 2^{-n}$. This is the set where $1/x > n + 2^{-n}$, of measure $1/(n + 2^{-n})$. It tends to $0$, but the convergence is not uniform, since $f$ is not bounded.

::: check chk:mfn-simple
1. Write $\varphi = 3 \cdot \mathbf{1}_{[0, 2]} - \mathbf{1}_{[1, 4]}$ in standard form.
2. For $f(x) = x$ on $[0, 3]$, draw $\varphi_1$ and $\varphi_2$.
3. Why is $\varphi_n \le f$ needed in the theorem, and not only $\varphi_n \to f$?
:::
