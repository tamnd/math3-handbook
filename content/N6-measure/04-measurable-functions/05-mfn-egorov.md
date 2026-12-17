---
title: Egorov's theorem
---

Pointwise convergence is weak, and [[uniform-convergence|uniform convergence]] (@def:uniform-convergence) is strong. Egorov's theorem says that on a set of finite measure the gap between them is small: a pointwise convergent sequence converges uniformly once we remove a set of small measure.

## A worked case

Let $f_n(x) = x^n$ on $[0, 1]$. At each $x < 1$, $f_n(x) \to 0$, and $f_n(1) = 1$. The convergence on $[0, 1)$ is not uniform: for each $n$ the point $x = 2^{-1/n}$ has $f_n(x) = \frac12$. The bad points crowd toward $1$.

Remove a short interval near $1$. On $[0, 1 - \delta]$,
$$ \sup_{0 \le x \le 1 - \delta} |f_n(x)| = (1 - \delta)^n \to 0 , $$
so the convergence there is uniform. The set $(1 - \delta, 1]$ that we removed has length $\delta$, as small as we like. @fig:mfn-egorov shows this.

::: figure fig:mfn-egorov {fig=n6-mfn-egorov width=0.8}
The functions $x^n$ on $[0, 1]$ for $n = 1, 2, 4, 8, 16, 32$. The dots mark the values $0.9^n$ at $x = 0.9$. Outside the shaded interval $(0.9, 1]$ each function is at most $0.9^n$, so for $n \ge 22$ it stays below the dashed line at height $0.1$.
:::

We cannot remove a null set instead. Off any null set $Z$, points of $(1 - \delta, 1)$ remain for each $\delta > 0$. So $\sup_{x \notin Z, x < 1} x^n = 1$ for each $n$, and the convergence is not uniform there.

## The theorem

::: definition def:mfn-almost-uniform (Almost uniform convergence)
Let $(X, \mathcal{A}, \mu)$ be a measure space. Functions $f_n$ converge to $f$ almost uniformly if for each $\varepsilon > 0$ there is a set $E \in \mathcal{A}$ with $\mu(E) < \varepsilon$ such that $f_n \to f$ uniformly on $X \setminus E$. This is **almost uniform convergence**.
:::

Almost uniform convergence implies convergence a.e. Take sets $E_k$ with $\mu(E_k) < 1/k$ off which $f_n \to f$ uniformly. Then $f_n \to f$ at each point off $Z = \bigcap_k E_k$, and $\mu(Z) = 0$. Egorov's theorem gives the converse on a space of finite measure.

::: theorem thm:mfn-egorov (Egorov)
Let $(X, \mathcal{A}, \mu)$ be a measure space with $\mu(X) < \infty$. Let $f_n$ and $f$ be measurable real functions on $X$ with $f_n \to f$ almost everywhere. Then $f_n \to f$ almost uniformly.
:::

::: proof
For integers $k, N \ge 1$ let
$$ E_{k, N} = \bigcup_{n \ge N} \big\{ |f_n - f| \ge 1/k \big\} , $$
the set of the points where some $f_n$ with $n \ge N$ is still $1/k$ away from $f$. These sets are measurable and, for fixed $k$, decrease in $N$. A point in all of them has $|f_n(x) - f(x)| \ge 1/k$ for infinitely many $n$, so $f_n(x) \not\to f(x)$. So $\bigcap_N E_{k, N}$ lies in a null set. Since $\mu(X) < \infty$, @thm:salg-continuity gives $\mu(E_{k, N}) \to 0$ as $N \to \infty$.

Fix $\varepsilon > 0$. For each $k$ choose $N_k$ with $\mu(E_{k, N_k}) < \varepsilon 2^{-k}$, and let $E = \bigcup_k E_{k, N_k}$. Then $\mu(E) < \sum_k \varepsilon 2^{-k} = \varepsilon$. A point $x \notin E$ lies outside each $E_{k, N_k}$, so $|f_n(x) - f(x)| < 1/k$ for all $n \ge N_k$. The bound does not depend on $x$, so $f_n \to f$ uniformly on $X \setminus E$.
:::

For $x^n$ the sets of the proof are explicit: $x^n \ge 1/k$ for some $n \ge N$ exactly when $x^N \ge 1/k$, so $E_{k, N} = [k^{-1/N}, 1]$.

## Computing the bad sets

The measure $\mu(E_{k, N})$ is what the proof needs. The package `examples/N6/simple` estimates it on a grid of $M$ cells, each of measure $1/M$.

::: algorithm alg:mfn-egorov (The set where a sequence is still far from its limit)
1. given $f_k$ and $f$ at the midpoints $x_1, \dots, x_M$ of $M$ cells of $[0, 1]$, a tolerance $\varepsilon$ and indices $N \le K$
2. count the points $x_i$ with $|f_k(x_i) - f(x_i)| \ge \varepsilon$ for some $k$ with $N \le k \le K$
3. return the count over $M$
:::

```go file=examples/N6/simple/simple.go region=slow
bad := 0
for _, x := range Midpoints(m) {
    for k := n; k <= kmax; k++ {
        if math.Abs(fk(k, x)-f(x)) >= eps {
            bad++
            break
        }
    }
}
return float64(bad) / float64(m)
```

For $f_k(x) = x^k$, $\varepsilon = 0.1$ and $M = 100\,000$ it returns $0.9$, $0.206$ and $0.023$ for $N = 1$, $10$ and $100$. These match $1 - 0.1^{1/N}$ to three places.

## Infinite measure

The theorem needs $\mu(X) < \infty$. On $\mathbb{R}$ with Lebesgue measure, let $f_n = \mathbf{1}_{[n, n + 1]}$, the sliding bump of @fig:mfn-sliding-bump. At each $x$, $f_n(x) = 0$ once $n > x$, so $f_n \to 0$ everywhere. Let $E$ be any measurable set with $m(E) < 1$. Then $[n, n + 1] \not\subseteq E$ for each $n$, so some $x \notin E$ has $f_n(x) = 1$. The convergence is not uniform off $E$. In the proof, every set $E_{1, N} = [N, \infty)$ has infinite measure.

::: figure fig:mfn-sliding-bump {fig=n6-mfn-sliding-bump width=0.85}
The bumps $f_n = \mathbf{1}_{[n, n + 1]}$ for $n = 0, 1, 2, 3, 4$, each in its own colour. Every bump has height $1$, but at a fixed $x$ we have $f_n(x) = 0$ as soon as $n > x$.
:::

::: check chk:mfn-egorov
1. For $f_n(x) = x^n$ on $[0, 1]$, find $N$ such that $x^n < 0.01$ for all $n \ge N$ and $x \le 0.95$.
2. Let $f_n = n \mathbf{1}_{(0, 1/n)}$ on $[0, 1]$. Show that $f_n \to 0$ everywhere, and find sets $E$ of small measure off which the convergence is uniform.
:::
