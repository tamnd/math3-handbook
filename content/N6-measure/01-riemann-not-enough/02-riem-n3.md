---
title: What N3 did and what is left
---

N3 already met the examples of @sec:riem-limits and repaired the integral on an interval. This section recalls what it did and what it does not give.

## Covering the rationals

Start with a computation. Put an open interval around each spike of @fig:riem-rational-spikes, centred at $r_n$ and of length $\varepsilon 2^{-n-1}$. For $\varepsilon = \frac1{10}$ the first five intervals have the lengths
$$ 0.025, \quad 0.0125, \quad 0.00625, \quad 0.003125, \quad 0.0015625 , $$
with sum $0.0484375$, and however many intervals we take, the sum stays at most $\varepsilon \sum_{n \ge 1} 2^{-n-1} = \frac{\varepsilon}{2} = 0.05$. These intervals cover every rational of $[0, 1]$. Since $\varepsilon$ was arbitrary, the rationals of $[0, 1]$ have [[measure-zero|measure zero]] in the sense of N3: for each $\varepsilon > 0$ they lie in a union of open intervals $I_1, I_2, \dots$ with $\sum_k |I_k| < \varepsilon$ (@def:leb-measure-zero).

The same cover works for every list.

::: proposition prop:riem-rationals-null (Countable sets have measure zero)
Every [[countable-set|countable]] set $A \subseteq \mathbb{R}$ has measure zero. In particular the set $\mathbb{Q}$ of all rationals, and the set $\mathbb{Q} \cap [0, 1]$, have measure zero.
:::

::: proof
If $A$ is finite or empty, list its points as $a_1, \dots, a_m$; otherwise list them as $a_1, a_2, \dots$ (@def:countable). Let $\varepsilon > 0$, and let $I_n$ be the open interval of length $\varepsilon 2^{-n-1}$ centred at $a_n$. Then $A \subseteq \bigcup_n I_n$ and $\sum_n |I_n| \le \varepsilon \sum_{n \ge 1} 2^{-n-1} = \frac{\varepsilon}{2} < \varepsilon$. The set $\mathbb{Q}$ is countable (@thm:rationals-countable), and so is its subset $\mathbb{Q} \cap [0, 1]$.
:::

The list $r_1, r_2, \dots$ of @fig:riem-rational-spikes orders the rationals of $[0, 1]$ by their denominators, and the program `slices` builds it in this order.

::: algorithm alg:riem-rationals (The rationals of the unit interval by denominator)
1. given a largest denominator $Q$
2. start the list with $0 = \frac01$ and $1 = \frac11$
3. for $q = 2, \dots, Q$
4. | for $p = 1, \dots, q - 1$
5. | | if $\gcd(p, q) = 1$, append $\frac{p}{q}$ to the list
6. return the list
:::

```go file=examples/N6/slices/slices.go region=rationals
rs := []Frac{{0, 1}, {1, 1}}
for q := 2; q <= qmax; q++ {
    for p := 1; p < q; p++ {
        if gcd(p, q) == 1 {
            rs = append(rs, Frac{p, q})
        }
    }
}
return rs
```

The test of the package checks that $Q = 8$ gives $23$ rationals with no repeats. It also checks that the cover of the proof, computed by `Cover`, has total length below $\varepsilon / 2$ and puts each $r_n$ inside its interval.

The opposite holds for intervals: an interval $[a, b]$ with $a < b$ does not have measure zero, since every cover of $[a, b]$ by open intervals has total length at least $b - a$ (@thm:leb-interval-not-null). Together with the proposition this gives a new proof that $[0, 1]$ is not countable (@ex:card-reals-uncountable). It also shows that measure zero is a statement about size and not about counting: the [[cantor-set|Cantor set]] is uncountable and has measure zero (@ex:leb-cantor-null).

## Lebesgue's criterion

The first result of N3 that explains the examples is Lebesgue's criterion: a bounded function on $[a, b]$ is Riemann integrable exactly when its points of discontinuity form a set of measure zero (@thm:leb-criterion). The Dirichlet function $D$ is discontinuous at every point of $[0, 1]$, and $[0, 1]$ does not have measure zero. The limit $\mathbf 1_S$ of the fat Cantor stages is discontinuous at every point of $S$, which has length $\frac12$. Volterra's derivative $V'$ is discontinuous at every point of $S$ too. [[thomae-function|Thomae's function]], on the other side, is discontinuous exactly at the rationals, a set of measure zero by @prop:riem-rationals-null, and it is integrable.

The criterion also suggests a cure. If the value of a function on a set of measure zero should not matter, then $D$, which is $0$ except on the null set $\mathbb{Q} \cap [0, 1]$, should have integral $0$.

## The integral of Riesz

N3 then built an integral in which this happens. A step function $\varphi$ has the integral $\sum_i c_i (x_i - x_{i-1})$ (@def:leb-step-function). An upper function is a limit almost everywhere of an increasing sequence of step functions with bounded integrals, A function is [[lebesgue-integrable|Lebesgue integrable]] if it is the difference of two upper functions, with the difference of their integrals as its integral (@def:leb-integrable, @def:leb-integral). For a Riemann integrable function the new integral agrees with the old one (@thm:leb-riemann-agree).

With this integral all three examples of @sec:riem-limits are repaired. The Dirichlet function is $0$ [[almost-everywhere|almost everywhere]], so it is integrable with integral $0$. The indicator $\mathbf 1_S$ is $1 - u$ for the upper function $u = \lim (1 - \varphi_k)$, so it is integrable with integral $1 - \frac12 = \frac12$. N3 also stated three theorems that this volume proves: monotone convergence (@thm:leb-monotone-convergence), dominated convergence (@thm:leb-dominated-convergence) and the completeness of $L^1$ (@thm:leb-l1-complete). Chapter 6 proves the first two and Chapter 8 the third.

## What is left

The integral of Riesz was built from step functions on one interval, and that limits it in four ways.

1. Sizes of sets. N3 decides whether a set has measure zero, but gives no theory of which sets have a length and how lengths behave under unions and limits.
2. Other spaces. It says nothing on the sphere, where we want area, or on the space of infinite sequences of coin tosses, where we want probability.
3. Other measures. A mass spread along a wire, the counting of points and the Stieltjes measure $dF$ of an increasing function should each come with an integral.
4. A general theory. The limit theorems, Fubini's theorem and differentiation should hold for every measure, with one proof each.

The rest of this chapter asks what the most natural notion of size on $\mathbb{R}$ would be, and finds that it cannot be defined on all sets.

::: check chk:riem-n3
1. Cover the set $\{1, \frac12, \frac13, \dots\}$ by open intervals of total length less than $\frac1{100}$.
2. Is the set of the numbers in $[0, 1]$ with a finite decimal expansion of measure zero?
3. Thomae's function is $0$ at the irrationals. What is its Riemann integral over $[0, 1]$, and why?
:::
