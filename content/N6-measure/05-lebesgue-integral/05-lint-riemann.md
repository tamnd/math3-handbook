---
title: The Riemann integral and the integral of N3
---

Riemann cuts the domain into small intervals and adds value times length. Lebesgue cuts the range into small slabs and adds height times measure. @fig:lint-riemann-lebesgue shows both sums for one function. For a continuous function on $[a, b]$ both sums tend to the same number. This section proves that the two integrals agree whenever the Riemann integral exists.

::: figure fig:lint-riemann-lebesgue {fig=n6-lint-riemann-lebesgue width=0.95}
The function $f(x) = 1 + \sin(3x)/2 + x/4$ on $[0, 3]$. Left: a Riemann sum with $12$ columns of width $\frac14$, each at the lowest value of $f$ on its column. Right: a Lebesgue sum with the slabs of height $\frac14$. The set under each slab is the set where $f$ is above its top, so the slabs lie under the graph, and some of these sets are unions of two intervals.
:::

## Riemann integrable functions

::: theorem thm:lint-riemann (Riemann integrable functions)
Let $f : [a, b] \to \mathbb{R}$ be Riemann integrable. Then $f$ is Lebesgue measurable and integrable on $[a, b]$ with Lebesgue measure, and
$$ \int_{[a, b]} f \, dm = \int_a^b f(x) \, dx . $$
:::

::: proof
A Riemann integrable function is bounded, so $f + c \ge 0$ for a constant $c$. The constant has the same integral in both senses, so by @thm:lint-linear we may take $f \ge 0$. Let $P_n$ cut $[a, b]$ into $2^n$ equal pieces, and let $s_n$ be the infimum of $f$ on each open piece and equal to $f$ at the points of $P_n$. As in the proof of @thm:leb-riemann-agree in N3, the $s_n$ are step functions, $0 \le s_1 \le s_2 \le \dots \le f$, and $\int_a^b s_n = L(f, P_n) \to \int_a^b f$. A step function is simple, and its integral for $m$ is its Riemann integral.

At each point where $f$ is continuous and that is not in any $P_n$, $s_n(x) \to f(x)$. By Lebesgue's criterion (@thm:leb-criterion) the points of discontinuity form a null set, and the points of all $P_n$ are countable. So $s_n \to f$ off a null set $N$. Then $f$ is Lebesgue measurable by @prop:mfn-ae-change, since Lebesgue measure is complete. The simple functions $s_n \mathbf{1}_{N^c}$ increase to $f \mathbf{1}_{N^c}$ at every point. By @thm:lint-simple-increasing and @prop:lint-zero-ae,
$$ \int f \, dm = \int f \mathbf{1}_{N^c} \, dm = \lim_n \int s_n \mathbf{1}_{N^c} \, dm = \lim_n L(f, P_n) = \int_a^b f(x) \, dx . $$
:::

So we keep the notation $\int_a^b f(x) \, dx$ for the integral over $[a, b]$ with Lebesgue measure. Points have measure $0$, so the integrals over $[a, b]$, $(a, b)$ and $[a, b)$ are equal.

The integral of N3 agrees with this one too. An upper function $u$ of @def:leb-upper-function is the limit almost everywhere of step functions $\varphi_n \uparrow u$ with bounded integrals. The simple functions $\varphi_n - \varphi_1 \ge 0$ increase to $u - \varphi_1$ almost everywhere. As in the proof above, @thm:lint-simple-increasing gives $\int (u - \varphi_1) \, dm = \lim \int_a^b (\varphi_n - \varphi_1)$, which is finite. So $u$ is integrable and $\int u \, dm$ is the integral of N3. A Lebesgue integrable function of N3 is a difference of two upper functions almost everywhere (@def:leb-integrable), so its two integrals agree as well.

## Improper integrals

An improper integral is a limit of integrals over $[a, b]$ as $b \to \infty$. For a nonnegative function, the Lebesgue integral over $[a, \infty)$ is this limit.

::: theorem thm:lint-improper (Improper integrals)
Let $f : [a, \infty) \to \mathbb{R}$ be Riemann integrable on each $[a, b]$. Then $f$ is integrable on $[a, \infty)$ with Lebesgue measure if and only if $\int_a^\infty |f(x)| \, dx$ converges. In this case
$$ \int_{[a, \infty)} f \, dm = \int_a^\infty f(x) \, dx = \lim_{b \to \infty} \int_a^b f(x) \, dx . $$
The same holds at an end where $f$ is not bounded, such as $\int_0^1$ for $f$ on $(0, 1]$.
:::

::: proof
The function $f$ is measurable on each $[a, n]$ by @thm:lint-riemann, so it is measurable on their union $[a, \infty)$. First let $g \ge 0$ be measurable on $[a, \infty)$. We show $\int g \, dm = \lim_{b \to \infty} \int g \mathbf{1}_{[a, b]} \, dm$. The right side is at most the left side, and it is the limit of an increasing function of $b$. Let $\varphi \le g$ be simple. The measure $\nu(E) = \int \varphi \mathbf{1}_E \, dm$ of @sec:lint-simple is continuous, so $\int \varphi \mathbf{1}_{[a, b]} \, dm \to \int \varphi \, dm$ as $b \to \infty$ along the integers. Each term is at most $\int g \mathbf{1}_{[a, b]} \, dm$. So $\int \varphi \, dm$ is at most the right side, and so is the supremum $\int g \, dm$.

Apply this to $g = |f|$, using @thm:lint-riemann on each $[a, b]$: $\int |f| \, dm = \lim_b \int_a^b |f(x)| \, dx$. This is finite exactly when the improper integral of $|f|$ converges. In that case apply the same step to $f^+$ and $f^-$, and subtract. The function $f^+ = \max(f, 0)$ is continuous wherever $f$ is, so it is Riemann integrable on each $[a, b]$ by @thm:leb-criterion, and so is $f^-$. The case of an end where $f$ is not bounded is the same, with $[c, 1]$ and $c \to 0^+$ in place of $[a, b]$.
:::

So the Lebesgue integral sees only the improper integrals that converge absolutely. The others are lost, as the next example shows. @fig:lint-sinc draws it.

::: figure fig:lint-sinc {fig=n6-lint-sinc width=0.9}
The function $\sin x / x$ on $(0, 4\pi]$ and, dashed, $|\sin x| / x$. The humps of $\sin x / x$ alternate in sign and shrink, so the improper integral converges. The humps of $|\sin x| / x$ all lie above the axis. The hump on $[(n - 1)\pi, n\pi]$ has an area of at least $2/(n\pi)$, and these numbers have an infinite sum.
:::

::: proposition prop:lint-sinc (The function sin x / x)
The improper Riemann integral $\int_0^\infty \frac{\sin x}{x} \, dx$ converges, but $\frac{\sin x}{x}$ is not integrable on $(0, \infty)$ with Lebesgue measure.
:::

::: proof
N1 shows that the improper integral converges (@exr:tech-sin-over-x). On $[(n - 1)\pi, n\pi]$ we have $x \le n\pi$, so
$$ \int_{(n - 1)\pi}^{n\pi} \frac{|\sin x|}{x} \, dx \ge \frac{1}{n\pi} \int_{(n - 1)\pi}^{n\pi} |\sin x| \, dx = \frac{2}{n\pi} . $$
So $\int_0^{N\pi} \frac{|\sin x|}{x} \, dx \ge \frac{2}{\pi} \sum_{n=1}^N \frac1n \to \infty$, and @thm:lint-improper shows that $\frac{\sin x}{x}$ is not integrable.
:::

Both $\int (\sin x / x)^+ \, dm$ and $\int (\sin x / x)^- \, dm$ are $\infty$. So the Lebesgue integral of $\sin x / x$ over $(0, \infty)$ does not exist, although the improper integral has the value $\pi/2$. This is the price of a theory in which the integral of a sum of functions is always the sum of their integrals, and in which rearranging does not change the value.

## Lebesgue sums on a computer

::: algorithm alg:lint-level-sum (A Lebesgue sum and a Riemann sum)
1. given $f$ on $[0, 1]$, a slab height $2^{-n}$ and $M$ equal cells with midpoints $x_i$
2. for each $i$ add $1/M$ to the measure of the slab $k = \lfloor 2^n f(x_i) \rfloor$
3. return the Lebesgue sum $\sum_k k \, 2^{-n} \cdot (\text{measure of slab } k)$ and the Riemann sum $\frac1M \sum_i f(x_i)$
:::

The measures of the slabs in step 2 are estimated on the grid. So the Lebesgue sum is the integral of the simple function $2^{-n} \lfloor 2^n f \rfloor$, which rounds $f$ down to the grid of slabs. The measure puts the weight $1/M$ on each midpoint. Step 2 and step 3 are

```go file=examples/N6/integral/integral.go region=levels
h := math.Ldexp(1, -n) // the height 2^-n of a slab
count := map[int]int{} // slab k = [k h, (k + 1) h) -> number of cells
for i := 0; i < m; i++ {
    x := (float64(i) + 0.5) / float64(m)
    count[int(math.Floor(f(x)/h))]++
}
sum := 0.0
for k, c := range count {
    sum += float64(k) * h * float64(c) / float64(m)
}
return sum
```

The tests use $f(x) = x \sin(1/x)$, whose exact integral over $[0, 1]$ is $\frac12 \sin 1 + \frac12 (\cos 1 - \frac{\pi}{2} + \operatorname{Si}(1)) \approx 0.37853$, where $\operatorname{Si}(1) = \int_0^1 \frac{\sin t}{t} \, dt$. With $M = 2^{20}$ the Riemann sum is within $10^{-5}$ of it, and for each $n$ the Lebesgue sum lies below the Riemann sum by less than $2^{-n}$. @exr:lint-level-compute asks for the errors.

::: check chk:lint-riemann
1. Is $\mathbf{1}_{\mathbb{Q} \cap [0, 1]}$ Riemann integrable? Is it Lebesgue integrable, and with what integral?
2. Does $\int_1^\infty \frac{\cos x}{x^2} \, dx$ exist as a Lebesgue integral?
3. Why does the Lebesgue sum of @alg:lint-level-sum lie below the Riemann sum on the same grid?
:::
