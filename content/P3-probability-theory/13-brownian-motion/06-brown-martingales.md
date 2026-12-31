---
title: Martingales, exits and the maximum
---

Start a path at $0$ and stop it when it leaves the interval $(-1, 2)$. The Go function `ExitLeft` runs $20\,000$ grid paths of mesh $1/1000$ from seed $8$. A fraction $0.6663$ of them leave at $-1$, and the mean exit time is $2.0573$. For the simple walk on the integers, the gambler's ruin gives the chance $\frac{2}{1 + 2} = \frac23$ to leave at $-1$ and the mean time $1 \cdot 2 = 2$ (part 1 of @prop:mart-gambler-ruin). @fig:brown-exit shows that Brownian motion obeys the same rules.

::: figure fig:brown-exit {fig=p3-brown-exit width=1.0 panels=2}
Brownian paths leaving an interval, from numpy seed $9$. (a) Eight grid paths of mesh $1/2000$, run until they leave $(-1, 2)$, in one colour when they leave at $2$ and in another when they leave at $-1$. (b) For $a = 1$ and $b = 0.5, 1, \ldots, 4$, the fraction of $4000$ grid paths of mesh $1/400$ that leave $(-a, b)$ at $-a$, as dots, against $b/(a + b)$.
:::

A grid path is checked only at the grid times. It may leave the interval between two of them and come back, so the grid sees the exit late. This explains why $2.0573$ is a little above $2$.

## Three martingales

Let $\mathcal{F}_t = \sigma(B_u : u \le t)$. As in Chapter 10, a process $(X_t)$ adapted to $(\mathcal{F}_t)$ with each $X_t$ integrable is a martingale if $\mathbb{E}[X_t \mid \mathcal{F}_s] = X_s$ for $s \le t$. A random time $\tau$ is a stopping time if $\{\tau \le t\} \in \mathcal{F}_t$ for each $t$.

::: proposition prop:brown-martingales (Martingales of Brownian motion)
The processes $B_t$, $B_t^2 - t$ and, for each $\theta \in \mathbb{R}$, $\exp(\theta B_t - \theta^2 t / 2)$ are martingales for $(\mathcal{F}_t)$.
:::

::: proof
All moments of normal variables are finite, so each variable is integrable. Let $s < t$ and $D = B_t - B_s$. By part 3 of @thm:brown-invariance, $D \sim N(0, t - s)$ is independent of $\mathcal{F}_s$. By @prop:cexp-independent, $\mathbb{E}[D \mid \mathcal{F}_s] = 0$ and $\mathbb{E}[D^2 \mid \mathcal{F}_s] = t - s$. So $\mathbb{E}[B_t \mid \mathcal{F}_s] = B_s$. Next, $B_t^2 = B_s^2 + 2 B_s D + D^2$. Taking out what is known (part 4 of @thm:cexp-properties) gives $\mathbb{E}[B_s D \mid \mathcal{F}_s] = B_s \, \mathbb{E}[D \mid \mathcal{F}_s] = 0$, so $\mathbb{E}[B_t^2 \mid \mathcal{F}_s] = B_s^2 + t - s$. Last, $e^{\theta B_t} = e^{\theta B_s} e^{\theta D}$ and $\mathbb{E} e^{\theta D} = e^{\theta^2 (t - s)/2}$, so $\mathbb{E}[e^{\theta B_t} \mid \mathcal{F}_s] = e^{\theta B_s} e^{\theta^2 (t - s)/2}$.
:::

::: lean prop:brown-martingales
:::

## Exit from an interval

::: proposition prop:brown-exit (Exit from an interval)
Let $a, b > 0$ and $\tau = \inf\{t \ge 0 : B_t \notin (-a, b)\}$. Then $\tau < \infty$ almost surely, and
$$ \mathbb{P}(B_\tau = -a) = \frac{b}{a + b} , \qquad \mathbb{E}[\tau] = ab . $$
:::

::: proof
The time $\tau$ is a stopping time, since by continuity $\tau \le t$ if and only if the distance from $B_q$ to the complement of $(-a, b)$ has the infimum $0$ over the rational $q \le t$ and $q = t$. If $\lvert B_k - B_{k-1} \rvert \ge a + b$ for some $k \le n$, the path has left $(-a, b)$ by the time $n$. These increments are independent $N(0, 1)$, so $\mathbb{P}(\tau > n) \le (1 - p)^n$ with $p = \mathbb{P}(\lvert Z \rvert \ge a + b) > 0$. Thus $\tau < \infty$ almost surely.

Fix $n$ and $N$, and let $\sigma_n = \lceil 2^n \tau \rceil / 2^n$, the first grid time of mesh $2^{-n}$ at or after $\tau$. The values $X_k = B_{k 2^{-n}}$ form a martingale for $\mathcal{G}_k = \mathcal{F}_{k 2^{-n}}$, and so does $X_k^2 - k 2^{-n}$, by @prop:brown-martingales. The time $2^n \sigma_n$ is a stopping time for $(\mathcal{G}_k)$, since $\{\sigma_n \le k 2^{-n}\} = \{\tau \le k 2^{-n}\}$. Optional stopping at the bounded time $2^n (\sigma_n \wedge N)$ (part 1 of @thm:mart-optional-stopping) gives
$$ \mathbb{E}\big[B_{\sigma_n \wedge N}\big] = 0 , \qquad \mathbb{E}\big[B_{\sigma_n \wedge N}^2\big] = \mathbb{E}[\sigma_n \wedge N] . $$
As $n \to \infty$, $\sigma_n \downarrow \tau$, so $B_{\sigma_n \wedge N} \to B_{\tau \wedge N}$ by continuity. The variables are bounded by $\sup_{s \le N} \lvert B_s \rvert$, which is square integrable by @eq:brown-doob. Dominated convergence gives $\mathbb{E}[B_{\tau \wedge N}] = 0$ and $\mathbb{E}[B_{\tau \wedge N}^2] = \mathbb{E}[\tau \wedge N]$.

Now let $N \to \infty$. Since $\lvert B_{\tau \wedge N} \rvert \le \max(a, b)$ and $\tau < \infty$, dominated convergence on the left and monotone convergence on the right give $\mathbb{E}[B_\tau] = 0$ and $\mathbb{E}[B_\tau^2] = \mathbb{E}[\tau]$. Let $q = \mathbb{P}(B_\tau = -a)$. Then $-aq + b(1 - q) = 0$, so $q = b/(a + b)$, and $\mathbb{E}[\tau] = a^2 q + b^2 (1 - q) = ab$.
:::

::: lean prop:brown-exit
:::

The proof shows a pattern: stop on a grid, use the discrete theorem of Chapter 10, and let the mesh tend to $0$ by continuity. For a walk with steps bounded by $c$, @prop:mart-exit-time gives only bounds on the mean exit time, since the walk can overshoot the ends. A continuous path has no overshoot, so the bounds become an equality.

## The maximum of a walk

The opening asked for $\mathbb{P}(\max_{t \le 1} B_t \ge 1)$. For the simple walk, the reflection principle of D1, Chapter 3 gives the exact law of the maximum $M_n = \max_{k \le n} S_k$. @fig:brown-reflection shows the idea.

::: figure fig:brown-reflection {fig=p3-brown-reflection width=0.9}
The reflection principle, from numpy seed $7$. A walk of $30$ steps reaches the level $a = 4$ at the time $T$ and ends below $a$. After $T$ the reflected walk, dashed, follows the mirror image in the level $a$, and it ends at $2a - S_{30}$.
:::

::: theorem thm:brown-walk-reflection (Reflection principle for the walk)
Let $a \ge 0$ and $b \le a$ be integers. Then
$$ \mathbb{P}(M_n \ge a, \, S_n = b) = \mathbb{P}(S_n = 2a - b) . $$
Hence $\mathbb{P}(M_n \ge a) = \mathbb{P}(S_n \ge a) + \mathbb{P}(S_n > a)$ and $\mathbb{P}(M_n = a) = \mathbb{P}(S_n = a) + \mathbb{P}(S_n = a + 1)$.
:::

::: proof
For a path $(s_0, \ldots, s_n)$ with $\max_k s_k \ge a$, let $T$ be the first $k$ with $s_k = a$. Put $s'_k = s_k$ for $k \le T$ and $s'_k = 2a - s_k$ for $k > T$. The new path also has the first visit to $a$ at $T$, so the map is its own inverse. It is a bijection on the paths with maximum at least $a$, and it sends the end $b$ to $2a - b$. Each of the $2^n$ paths has the probability $2^{-n}$. So the paths with $M_n \ge a$ and $S_n = b$ are as likely as those with $M_n \ge a$ and $S_n = 2a - b$. Since $2a - b \ge a$, the second condition implies the first, and the formula follows. Summing over $b < a$ gives $\mathbb{P}(M_n \ge a, S_n < a) = \mathbb{P}(S_n > a)$, which gives the second formula. The third is the difference of the second at $a$ and at $a + 1$.
:::

::: lean thm:brown-walk-reflection
:::

This is D1, @thm:reflection-principle, in the language of walks. For $n = 10$, the Go function `WalkMaxCount` goes through all $1024$ paths. The numbers of paths with $M_{10} = 0, 1, \ldots, 10$ are $252, 210, 210, 120, 120, 45, 45, 10, 10, 1, 1$, as the third formula predicts: $\binom{10}{5}$, then $\binom{10}{6}$ twice, and so on.

::: algorithm alg:brown-walk-max (The law of the maximum of a walk) {lean="none: checked by the Go tests"}
```go file=examples/P3/brownian/brownian.go region=walkmax
// WalkMaxLaw returns P(M_n = a) for a = 0, ..., n, where M_n is the maximum
// of S_0 = 0, S_1, ..., S_n. By the reflection principle P(M_n >= a) equals
// P(S_n >= a) + P(S_n > a), so P(M_n = a) = P(S_n = a) + P(S_n = a + 1).
func WalkMaxLaw(n int) []float64 {
    s := WalkLaw(n)
    at := func(x int) float64 {
        if x > n {
            return 0
        }
        return s[x+n]
    }
    m := make([]float64, n+1)
    for a := 0; a <= n; a++ {
        m[a] = at(a) + at(a+1)
    }
    return m
}

```
:::

Divide by $\sqrt{n}$. By the central limit theorem (@thm:chf-clt), $\mathbb{P}(S_n > x\sqrt{n}) \to 1 - \Phi(x)$. Each single value has $\mathbb{P}(S_n = k) \le \binom{n}{\lfloor n/2 \rfloor} 2^{-n} \to 0$. So
$$ \mathbb{P}\big(M_n \ge x \sqrt{n}\big) \to 2\big(1 - \Phi(x)\big) = \mathbb{P}(\lvert Z \rvert \ge x) , $$ {#eq:brown-walk-max-limit}
and $M_n / \sqrt{n} \Rightarrow \lvert Z \rvert$. For $x = 1$ the exact values from `WalkMaxLaw` are $0.3197$ for $n = 100$, and $0.3173$ for $n = 10^4$ and $n = 10^6$. The limit is $2(1 - \Phi(1)) = 0.3173$. @fig:brown-maximum compares the law of $M_n / \sqrt{n}$ with the law of $\lvert Z \rvert$.

::: figure fig:brown-maximum {fig=p3-brown-maximum width=1.0 panels=2}
The maximum of a walk, from numpy seed $8$. (a) A histogram of $M_n / \sqrt{n}$ for $20\,000$ walks of $n = 900$ steps, with bins of width $0.2$ that hold six values of $M_n$ each, against the density $2\varphi(x)$ of $\lvert Z \rvert$. (b) The exact tail $\mathbb{P}(M_n \ge x\sqrt{n})$ for $n = 100$ from @thm:brown-walk-reflection, as dots, against $2(1 - \Phi(x))$.
:::

The same law holds for Brownian motion, in Bachelier's form.

::: proposition prop:brown-maximum (Maximum of Brownian motion)
For $a > 0$ and $t > 0$,
$$ \mathbb{P}\Big(\max_{s \le t} B_s \ge a\Big) = 2 \, \mathbb{P}(B_t \ge a) = \mathbb{P}(\lvert B_t \rvert \ge a) . $$
:::

::: lean prop:brown-maximum
:::

We state this without proof. One proof reflects the Brownian path at the first visit to $a$, and needs the strong Markov property of P4. Another passes from the walk to Brownian motion by Donsker's theorem in @sec:brown-next. By @eq:brown-max-scaling it suffices to take $t = 1$, and then the formula is the limit in @eq:brown-walk-max-limit.

::: check chk:brown-martingales
1. Find $\mathbb{P}(B_\tau = 3)$ and $\mathbb{E}[\tau]$ for the exit from $(-1, 3)$.
2. Use the third formula of @thm:brown-walk-reflection to find $\mathbb{P}(M_4 = 1)$, and check it by listing the $16$ paths.
3. Use @prop:brown-maximum to find $\mathbb{P}(\max_{s \le 4} B_s \ge 2)$ in terms of $\Phi$.
:::
