---
title: Sobolev spaces on the circle
---

By @prop:fser-derivative, a derivative multiplies $\hat f(n)$ by $i n$. If $f'$ is in $L^2(\mathbb{T})$, then $\sum n^2 |\hat f(n)|^2 < \infty$ by Parseval's identity. Counting derivatives by the growth of the weight that the coefficients can carry gives a scale of spaces with a real index.

::: definition def:ltwo-sobolev (Sobolev space on the circle)
Let $s \ge 0$. The **Sobolev space on the circle** $H^s(\mathbb{T})$ is the space of the $f \in L^2(\mathbb{T})$ with
$$ \lVert f \rVert_{H^s}^2 = \sum_{n \in \mathbb{Z}} (1 + n^2)^s \, |\hat f(n)|^2 < \infty . $$
:::

::: lean def:ltwo-sobolev
:::

So $H^0(\mathbb{T}) = L^2(\mathbb{T})$, and $H^s(\mathbb{T}) \subseteq H^t(\mathbb{T})$ for $t < s$. By @thm:ltwo-riesz-fischer, $H^s(\mathbb{T})$ is the set of the $f$ for which $((1 + n^2)^{s/2} \hat f(n))$ lies in $\ell^2(\mathbb{Z})$, and it is a Hilbert space. For an integer $s$ it is the space of the functions with $s$ derivatives in $L^2$.

::: proposition prop:ltwo-sobolev-derivatives (Sobolev spaces of integer order) {lean="none: Mathlib has no Sobolev spaces on the circle and no characterization by absolutely continuous derivatives"}
Let $k \ge 1$ be an integer and $f \in L^2(\mathbb{T})$. Then $f \in H^k(\mathbb{T})$ if and only if $f$ equals almost everywhere a function $g \in C^{k-1}(\mathbb{T})$ such that $g^{(k-1)}$ is absolutely continuous on $[-\pi, \pi]$ and $g^{(k)} \in L^2(\mathbb{T})$. Then
$$ \lVert f \rVert_{H^k}^2 = \sum_{j=0}^{k} \binom{k}{j} \lVert g^{(j)} \rVert_2^2 . $$ {#eq:ltwo-sobolev-norm}
:::

::: proof
First, let $G$ be absolutely continuous on $[-\pi, \pi]$ with $G(-\pi) = G(\pi)$. Then $G' \in L^1$ and $G(\theta) = G(-\pi) + \int_{-\pi}^{\theta} G'$ (@thm:ldiff-ftc, applied to the real and imaginary parts), and $\widehat{G'}(0) = 0$. For $n \ne 0$, Fubini's theorem (@thm:fub-fubini) gives
$$ \hat G(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} G'(t) \int_{t}^{\pi} e^{-i n \theta} \, d\theta \, dt = \frac{1}{2\pi} \int_{-\pi}^{\pi} G'(t) \, \frac{e^{-i n t} - (-1)^n}{i n} \, dt = \frac{\widehat{G'}(n)}{i n} . $$
So $\widehat{G'}(n) = i n \hat G(n)$ for every $n$, as in @prop:fser-derivative.

If $g$ is as in the statement, apply this to $g^{(k-1)}, \dots, g$. This gives $\widehat{g^{(j)}}(n) = (i n)^j \hat f(n)$ for $j \le k$. Expand $(1 + n^2)^k = \sum_j \binom{k}{j} n^{2j}$ and apply @eq:ltwo-parseval to each $g^{(j)}$. This gives @eq:ltwo-sobolev-norm, and so $f \in H^k(\mathbb{T})$.

Conversely, let $f \in H^1(\mathbb{T})$. Then $\sum n^2 |\hat f(n)|^2 < \infty$, so by @thm:ltwo-riesz-fischer there is $h \in L^2(\mathbb{T})$ with $\hat h(n) = i n \hat f(n)$, and $\hat h(0) = 0$. Let $G(\theta) = \int_{-\pi}^{\theta} h$. By @thm:ldiff-ftc, again for the real and imaginary parts, it is absolutely continuous with $G' = h$ almost everywhere, and $G(\pi) = 2\pi \hat h(0) = 0 = G(-\pi)$. By the first step, $\hat G(n) = \hat f(n)$ for $n \ne 0$. So $g = G + \hat f(0) - \hat G(0)$ has the coefficients of $f$, and $g = f$ almost everywhere by part 3 of @thm:ltwo-parseval-fejer. For $k \ge 2$, $h$ lies in $H^{k-1}(\mathbb{T})$, so by induction on $k$ it equals almost everywhere a function $\tilde h \in C^{k-2}(\mathbb{T})$ with $\tilde h^{(k-2)}$ absolutely continuous and $\tilde h^{(k-1)} \in L^2(\mathbb{T})$. Replacing $h$ by $\tilde h$ does not change $G$, and now $G' = \tilde h$ everywhere by @thm:ftc-first, since $\tilde h$ is continuous. So $g \in C^{k-1}(\mathbb{T})$ with $g' = \tilde h$, and $g$ has the smoothness of the statement.
:::

Above order $\frac12$ the functions of $H^s(\mathbb{T})$ are continuous.

::: theorem thm:ltwo-sobolev-embedding (Sobolev embedding on the circle) {lean="none: Mathlib has no Sobolev spaces on the circle"}
Let $s > \frac12$ and $f \in H^s(\mathbb{T})$. Then
$$ \sum_{n \in \mathbb{Z}} |\hat f(n)| \le C_s \lVert f \rVert_{H^s} , \qquad C_s^2 = \sum_{n \in \mathbb{Z}} \frac{1}{(1 + n^2)^s} < \infty . $$
So $S_N f$ converges absolutely and uniformly to a continuous function $g$, with $g = f$ almost everywhere and $|g(\theta)| \le C_s \lVert f \rVert_{H^s}$ for every $\theta$.
:::

::: proof
Write $|\hat f(n)| = (1 + n^2)^{s/2} |\hat f(n)| \cdot (1 + n^2)^{-s/2}$ and apply the Cauchy-Schwarz inequality for sequences. The constant is finite since $(1 + n^2)^{-s} \le |n|^{-2s}$ for $n \ne 0$ and $2s > 1$. The rest is @thm:fser-absolute-convergence, and $|g(\theta)| \le \sum |\hat f(n)|$.
:::

For $s = 1$, the constant is $C_1^2 = \sum_n \frac{1}{1 + n^2}$. Chapter 7 computes this sum.

Each threshold can be read from the decay of the coefficients. The square wave has $|\hat f(n)| = \frac{2}{\pi |n|}$ for odd $n$, so the terms $(1 + n^2)^s |\hat f(n)|^2$ are of the order $n^{2s - 2}$. The series converges exactly when $2s - 2 < -1$, so the square wave lies in $H^s(\mathbb{T})$ exactly for $s < \frac12$. At $s = \frac12$ the terms behave like $\frac{4}{\pi^2 n}$, a divergent series. Since it jumps, the square wave cannot lie in any $H^s$ with $s > \frac12$, by @thm:ltwo-sobolev-embedding.

The triangle wave has $|\hat f(n)| = \frac{2}{\pi n^2}$ for odd $n$, with terms of the order $n^{2s - 4}$. It lies in $H^s(\mathbb{T})$ exactly for $s < \frac32$. It lies in $H^1(\mathbb{T})$ since its derivative, the square wave, is in $L^2$, and it does not lie in $H^2(\mathbb{T})$ since that derivative jumps. The Poisson kernel $P_{1/2}$ has $\hat P_{1/2}(n) = 2^{-|n|}$ (part 1 of @prop:fejr-poisson-good), so it lies in every $H^s(\mathbb{T})$. @fig:ltwo-sobolev shows the three functions.

::: figure fig:ltwo-sobolev {fig=n8-ltwo-sobolev width=0.95}
(a) The square wave, the triangle wave and the Poisson kernel $P_{1/2}$ on $[-\pi, \pi]$. (b) Their coefficients $|\hat f(n)|$ for $n = 1, \dots, 41$, on logarithmic scales. The slopes $-1$ and $-2$ give the thresholds $s < \frac12$ and $s < \frac32$. The coefficients $2^{-n}$ of $P_{1/2}$ fall faster than every power, and $P_{1/2}$ lies in every $H^s(\mathbb{T})$.
:::

The norm can be computed from the coefficients, truncated at $|n| \le N$.

::: algorithm alg:ltwo-sobolev (Sobolev norm from the coefficients)
1. input: the coefficients $c_n$ for $|n| \le N$, an order $s \ge 0$
2. return $\big( \sum_{|n| \le N} (1 + n^2)^s |c_n|^2 \big)^{1/2}$
:::

```go file=examples/N8/parseval/parseval.go region=sobolev
sum := 0.0
for n := -N; n <= N; n++ {
    a := cmplx.Abs(c(n))
    sum += math.Pow(1+float64(n*n), s) * a * a
}
return math.Sqrt(sum)
```

For the square wave and $s = 0.4$, the truncated norm grows by $0.037$ from $N = 10^4$ to $N = 10^5$. It converges, but slowly, since the terms decay like $n^{-1.2}$.

::: check chk:ltwo-sobolev
1. Compute $\lVert e_n \rVert_{H^s}$. Why is there no bound $\lVert f \rVert_{H^1} \le C \lVert f \rVert_2$?
2. With which $s$ can @thm:ltwo-sobolev-embedding be applied to the triangle wave?
3. Use @eq:ltwo-sobolev-norm to compute $\lVert \cos \theta \rVert_{H^2}$, and check it with @def:ltwo-sobolev.
:::
