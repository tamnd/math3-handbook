---
title: "Lipschitz coefficients"
---

For an ordinary equation $x' = b(t, x)$ with $b$ Lipschitz in $x$, Picard's iteration $x_{n+1}(t) = x_0 + \int_0^t b(s, x_n(s)) \, ds$ converges, and Grönwall's lemma proves uniqueness. Both steps carry over to @eq:ssde-sde. The supremum norm on paths is replaced by the mean of the squared supremum, and Doob's inequality controls the stochastic integral in that norm.

Throughout this section there is a constant $K$ such that for all $t \ge 0$ and $x, y \in \mathbb{R}^d$
$$ \lvert b(t, x) - b(t, y) \rvert + \lvert \sigma(t, x) - \sigma(t, y) \rvert \le K \lvert x - y \rvert , \qquad \lvert b(t, x) \rvert + \lvert \sigma(t, x) \rvert \le K (1 + \lvert x \rvert) . $$ {#eq:ssde-lipschitz}

::: lemma lem:ssde-gronwall (Grönwall's lemma)
Let $g$ be a bounded Borel function on $[0, T]$, and let $a \ge 0$ and $L \ge 0$ be constants with
$$ g(t) \le a + L \int_0^t g(s) \, ds \quad \text{for all } t \in [0, T] . $$
Then $g(t) \le a e^{L t}$ for all $t \in [0, T]$.
:::

::: proof
Let $\lvert g \rvert \le G$. Insert the inequality into its own right side. Since $L \ge 0$, the integral keeps the order, and after $n$ steps
$$ g(t) \le a \sum_{k = 0}^{n - 1} \frac{(L t)^k}{k!} + L^n \int_{0 < s_n < \dots < s_1 < t} g(s_n) \, ds_n \cdots ds_1 \le a \sum_{k = 0}^{n - 1} \frac{(L t)^k}{k!} + G \frac{(L t)^n}{n!} , $$
because the simplex $\{ 0 < s_n < \dots < s_1 < t \}$ has the volume $t^n/n!$. As $n \to \infty$ the right side tends to $a e^{L t}$.
:::

For a continuous adapted process $Y$ in $\mathbb{R}^d$ with $\mathbb{E} \sup_{t \le T} \lvert Y_t \rvert^2 < \infty$ for every $T$, and for $\xi \in L^2$, let
$$ \Phi(Y)_t = \xi + \int_0^t b(s, Y_s) \, ds + \int_0^t \sigma(s, Y_s) \, dB_s . $$
A solution of @eq:ssde-integral is a fixed point $\Phi(X) = X$.

::: theorem thm:ssde-existence (Existence and uniqueness, Itô)
Let $b$ and $\sigma$ satisfy @eq:ssde-lipschitz, and let $\xi$ be $\mathcal{F}_0$-measurable with $\mathbb{E} \lvert \xi \rvert^2 < \infty$. Then @eq:ssde-sde has a strong solution $X$ from $\xi$ with $\mathbb{E} \sup_{t \le T} \lvert X_t \rvert^2 < \infty$ for every $T$, and pathwise uniqueness holds.
:::

::: proof
Fix $T$, and let $L = 2 K^2 (T + 4)$.

*Step 1: the contraction estimate.* For processes $Y$ and $Y'$ as above and $t \le T$,
$$ \mathbb{E} \sup_{u \le t} \lvert \Phi(Y)_u - \Phi(Y')_u \rvert^2 \le L \int_0^t \mathbb{E} \lvert Y_s - Y'_s \rvert^2 \, ds . $$ {#eq:ssde-contraction}
The difference is $D_u + M_u$ with $D_u = \int_0^u (b(s, Y_s) - b(s, Y'_s)) \, ds$ and $M_u = \int_0^u (\sigma(s, Y_s) - \sigma(s, Y'_s)) \, dB_s$, and $\lvert D + M \rvert^2 \le 2 \lvert D \rvert^2 + 2 \lvert M \rvert^2$. By the Cauchy-Schwarz inequality and @eq:ssde-lipschitz, $\lvert D_u \rvert^2 \le u \int_0^u \lvert b(s, Y_s) - b(s, Y'_s) \rvert^2 \, ds \le T K^2 \int_0^t \lvert Y_s - Y'_s \rvert^2 \, ds$ for $u \le t$. Write $\Delta_s = \sigma(s, Y_s) - \sigma(s, Y'_s)$. By @prop:itoi-stopping (2) and $\langle B^j, B^k \rangle_t = \delta_{jk} t$, the component $M^i = \sum_j \int \Delta_{ij} \, dB^j$ has $\langle M^i \rangle_t = \sum_j \int_0^t \Delta_{ij}(s)^2 \, ds$, and $\mathbb{E} \int_0^t \lvert \Delta_s \rvert^2 \, ds \le K^2 \int_0^t \mathbb{E} \lvert Y_s - Y'_s \rvert^2 \, ds < \infty$. So each $M^i$ is a square integrable martingale on $[0, t]$ by @cor:itoi-isometry, and Doob's inequality @eq:ctm-doob-lp with $p = 2$ gives
$$ \mathbb{E} \sup_{u \le t} \lvert M_u \rvert^2 \le \sum_i \mathbb{E} \sup_{u \le t} (M^i_u)^2 \le 4 \sum_i \mathbb{E} (M^i_t)^2 = 4 \, \mathbb{E} \int_0^t \lvert \Delta_s \rvert^2 \, ds \le 4 K^2 \int_0^t \mathbb{E} \lvert Y_s - Y'_s \rvert^2 \, ds . $$
Adding the two parts gives @eq:ssde-contraction with $2(T K^2 + 4 K^2) = L$. The same steps with the growth bound in @eq:ssde-lipschitz show $\mathbb{E} \sup_{t \le T} \lvert \Phi(Y)_t \rvert^2 < \infty$, so $\Phi(Y)$ is again a process of the same kind.

*Step 2: existence.* Let $X^0_t = \xi$ and $X^{n + 1} = \Phi(X^n)$, and let $D_n(t) = \mathbb{E} \sup_{u \le t} \lvert X^{n + 1}_u - X^n_u \rvert^2$. By @eq:ssde-contraction, $D_n(t) \le L \int_0^t D_{n - 1}(s) \, ds$, and by induction $D_n(t) \le D_0(T) (L t)^n / n!$. By Chebyshev's inequality,
$$ \sum_n \mathbb{P} \Big( \sup_{t \le T} \lvert X^{n + 1}_t - X^n_t \rvert > 2^{-n} \Big) \le D_0(T) \sum_n \frac{(4 L T)^n}{n!} < \infty , $$
so by the lemma of Borel and Cantelli the series $\sum_n (X^{n + 1} - X^n)$ converges uniformly on $[0, T]$, almost surely. Its limit $X$ is continuous and adapted, since the filtration is complete. The norms $D_n(T)^{1/2}$ have a finite sum, so $X^n \to X$ also in the sense $\mathbb{E} \sup_{t \le T} \lvert X^n_t - X_t \rvert^2 \to 0$, and $\mathbb{E} \sup_{t \le T} \lvert X_t \rvert^2 < \infty$. By @eq:ssde-contraction with $Y = X^n$ and $Y' = X$, $\Phi(X^n) \to \Phi(X)$ in the same sense. But $\Phi(X^n) = X^{n + 1} \to X$, so $\Phi(X) = X$ on $[0, T]$. The iterates do not depend on $T$, so $X$ solves @eq:ssde-integral for all $t$.

*Step 3: uniqueness.* Let $X$ and $X'$ be two strong solutions from $\xi$, with no assumption on their moments. Let $\tau_N = \inf \{ t : \lvert X_t \rvert \ge N \text{ or } \lvert X'_t \rvert \ge N \}$, so $\tau_N = 0$ on $\{ \lvert \xi \rvert \ge N \}$, and let $g(t) = \mathbb{E} \sup_{u \le t} \lvert X_{u \wedge \tau_N} - X'_{u \wedge \tau_N} \rvert^2$, a function bounded by $4 N^2$. By @prop:itoi-stopping (3) the stopped difference is $\int_0^{u} \mathbf{1}_{s \le \tau_N} (b(s, X_s) - b(s, X'_s)) \, ds + \int_0^u \mathbf{1}_{s \le \tau_N} (\sigma(s, X_s) - \sigma(s, X'_s)) \, dB_s$, and the integrands are bounded by $K \lvert X_{s \wedge \tau_N} - X'_{s \wedge \tau_N} \rvert$. The argument of Step 1 gives $g(t) \le L \int_0^t g(s) \, ds$, and @lem:ssde-gronwall with $a = 0$ gives $g = 0$. So $X = X'$ on $[0, \tau_N \wedge T]$. Since the paths are continuous, $\tau_N \to \infty$, and $X$ and $X'$ are indistinguishable.
:::

Each iterate $X^n$ is built from $\xi$ and the increments of $B$, so the solution is adapted to the completed filtration generated by $\xi$ and $B$, as Section 5.2 announced. The iteration converges fast: in Step 2 the distances fall like $(L T)^n / n!$, faster than any geometric sequence. The algorithm below runs the iteration on a grid, with left sums in place of both integrals, for $d = m = 1$.

::: algorithm alg:ssde-picard (Picard iterates on a grid)
The array `iter[i]` holds the $i$-th iterate at the grid points $k h$, and each iterate is computed from the previous one.

```go file=examples/P6/sde/sde.go region=picard
for i := 1; i <= n; i++ {
    prev, next := iter[i-1], make([]float64, len(dB)+1)
    next[0] = x0
    for k, w := range dB {
        next[k+1] = next[k] + b(prev[k])*h + sigma(prev[k])*w
    }
    iter[i] = next
}
```
:::

On the grid the $n$-th iterate agrees with the scheme of Section 5.9 at the first $n + 1$ grid points, since a value at the grid point $k$ depends on the previous iterate only at the grid points before $k$. For $dX = X \, dB$ from $1$ on $[0, 1]$ with $2000$ steps, the largest distance between the iterate and the scheme is $1.92$ for $n = 0$, $0.0568$ for $n = 4$, $7.7 \times 10^{-4}$ for $n = 8$ and $5.0 \times 10^{-6}$ for $n = 12$ (@fig:ssde-picard).

::: figure fig:ssde-picard {fig=p6-ssde-picard width=0.95}
Picard's iteration for $dX = X \, dB$ from $1$ on one path with $2000$ steps on $[0, 1]$. (a) The iterates $X^0, \dots, X^4$ (thin, darker with larger $n$) and the limit (thick). (b) The decimal logarithm of the largest distance between $X^n$ and the limit, for $n = 0, \dots, 12$. The points bend down, as $(L T)^n / n!$ does.
:::

The same Grönwall argument shows that the solution depends continuously on its start. Write $X^x$ for the solution from a fixed $x \in \mathbb{R}^d$.

::: proposition prop:ssde-dependence (Dependence on the start)
Under @eq:ssde-lipschitz, let $X$ and $Y$ be the solutions from $\xi$ and $\eta$ in $L^2$. Then for every $T$
$$ \mathbb{E} \sup_{t \le T} \lvert X_t - Y_t \rvert^2 \le 3 \, e^{3 K^2 (T + 4) T} \, \mathbb{E} \lvert \xi - \eta \rvert^2 . $$ {#eq:ssde-dependence}
In particular $\mathbb{E} \sup_{t \le T} \lvert X^x_t - X^y_t \rvert^2 \le C \lvert x - y \rvert^2$ with $C = 3 e^{3 K^2 (T + 4) T}$.
:::

::: proof
Now $X - Y = (\xi - \eta) + D + M$ with $D$ and $M$ as in Step 1 for $Y$ and $Y'$ replaced by $X$ and $Y$, and $\lvert \xi - \eta + D + M \rvert^2 \le 3 (\lvert \xi - \eta \rvert^2 + \lvert D \rvert^2 + \lvert M \rvert^2)$. The bounds of Step 1 give, for $g(t) = \mathbb{E} \sup_{u \le t} \lvert X_u - Y_u \rvert^2$,
$$ g(t) \le 3 \, \mathbb{E} \lvert \xi - \eta \rvert^2 + 3 K^2 (T + 4) \int_0^t g(s) \, ds . $$
The function $g$ is bounded by @thm:ssde-existence, and @lem:ssde-gronwall gives the claim.
:::

::: check chk:ssde-lipschitz
1. Does $b(x) = \sin x$ with $\sigma(x) = \sqrt{1 + x^2}$ satisfy @eq:ssde-lipschitz? Find a constant $K$.
2. Where does Step 3 of the proof use that the solutions are continuous?
:::
