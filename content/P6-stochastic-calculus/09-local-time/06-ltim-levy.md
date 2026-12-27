---
title: "The theorem of Lévy"
---

Tanaka's formula writes $\lvert B \rvert = W + L^0$, with $W = \int \operatorname{sgn}(B) \, dB$ a Brownian motion. The process $\lvert B \rvert$ stays at or above $0$, and $L^0$ pushes it up only when it is at $0$. The next lemma shows that this description determines $L^0$ from $W$.

::: lemma lem:ltim-skorokhod (Skorokhod's reflection lemma)
Let $y : [0, \infty) \to \mathbb{R}$ be continuous with $y(0) \ge 0$. There is exactly one pair $(z, l)$ of continuous functions such that

1. $z = y + l$ and $z \ge 0$;
2. $l$ is increasing and $l(0) = 0$;
3. $\int_0^\infty \mathbf{1}\{z(s) > 0\} \, dl(s) = 0$.

It is given by
$$ l(t) = \max\Big( 0, \sup_{s \le t} (-y(s)) \Big) , \qquad z(t) = y(t) + l(t) . $$ {#eq:ltim-skorokhod}
:::

::: proof
*Existence.* The function $l$ of @eq:ltim-skorokhod is continuous and increasing, $l(0) = \max(0, -y(0)) = 0$, and $z(t) \ge y(t) - y(t) = 0$. Let $z(t) > 0$, that is, $l(t) > -y(t)$. By continuity there is $\delta > 0$ with $-y(r) < l(t)$ for $r \in [t, t + \delta)$, and then $l(s) = \max(l(t), \sup_{t \le r \le s} (-y(r))) = l(t)$ for $s \in [t, t + \delta)$. So on each interval of the open set $\{z > 0\}$, the continuous function $l$ is constant to the right of every point, hence constant. The open set is a countable union of such intervals, each of $dl$-measure $0$, which is 3.

*Uniqueness.* Let $(z', l')$ be a second pair, and $w = z - z' = l - l'$. It is continuous, of finite variation and $w(0) = 0$. Itô's formula for $x^2$ and the process $w$, whose bracket is $0$, is the chain rule $w(t)^2 = 2 \int_0^t w \, dw$ (@thm:itof-ito). So
$$ w(t)^2 = 2 \int_0^t (z - z') \, dl - 2 \int_0^t (z - z') \, dl' = -2 \int_0^t z' \, dl - 2 \int_0^t z \, dl' \le 0 , $$
since $z = 0$ where $l$ grows and $z' = 0$ where $l'$ grows, by 3. So $w = 0$.
:::

@lem:ltim-skorokhod is **Skorokhod's reflection lemma**, and the map $y \mapsto (z, l)$ is the map of Skorokhod. It is Lipschitz for the supremum norm on each $[0, t]$, with the constant $1$ for $l$ and $2$ for $z$ (@exr:ltim-skorokhod-lipschitz), so it is continuous and measurable on the space of paths. @fig:ltim-skorokhod shows it on a Brownian path.

::: figure fig:ltim-skorokhod {fig=p6-ltim-skorokhod width=0.75}
The map of Skorokhod for $y = 0.3 + W$, with $W$ a Brownian path on $[0, 1]$: the input $y$ (dotted), the pushing term $l$ (dashed) and $z = y + l \ge 0$ (solid). The term $l$ is $0$ until $y$ first reaches $0$, near $t = 0.34$, and it grows only when $z = 0$. At $t = 1$, $l = -\min y = 1.1947$.
:::

::: algorithm alg:ltim-skorokhod (The map of Skorokhod)
The function `Skorokhod` computes @eq:ltim-skorokhod along a sequence $y_0 \ge 0, y_1, \ldots$ with one running maximum.

```go file=examples/P6/localtime/localtime.go region=skorokhod
m := 0.0
for k, v := range y {
    m = math.Max(m, -v)
    l[k] = m
    z[k] = v + m
}
```
:::

::: theorem thm:ltim-levy (Lévy's theorem)
Let $B$ be a Brownian motion from $0$, $S_t = \max_{s \le t} B_s$, and $L^0$ its local time at $0$. The processes $(S_t - B_t, S_t)_{t \ge 0}$ and $(\lvert B_t \rvert, L^0_t)_{t \ge 0}$ have the same law. In particular $L^0_t$, $S_t$ and $\lvert B_t \rvert$ have the same law for each $t$.
:::

::: proof
Let $W = \int \operatorname{sgn}(B) \, dB$, a Brownian motion by @ex:bdg-sgn-bm. By @thm:ltim-tanaka, $\lvert B \rvert = W + L^0$, with $\lvert B \rvert \ge 0$, $L^0$ continuous and increasing from $0$, and $L^0$ growing only when $\lvert B \rvert = 0$. So $(\lvert B \rvert, L^0)$ is the pair of @lem:ltim-skorokhod for $y = W$, and by uniqueness
$$ L^0_t = \sup_{s \le t} (-W_s) , \qquad \lvert B_t \rvert = W_t + \sup_{s \le t} (-W_s) , $$
since $W_0 = 0$. Put $\beta = -W$, a Brownian motion with the running maximum $\sup_{s \le t} \beta_s = L^0_t$. Then $(\lvert B \rvert, L^0) = (\max \beta - \beta, \max \beta)$, the same measurable map applied to the Brownian motion $\beta$ that gives $(S - B, S)$ from $B$. So the two pairs have the same law. The last claim follows from @cor:ctm-maximum, part 2.
:::

The proof shows more than equality in law: $L^0_t$ is the running maximum of the Brownian motion $-\int_0^t \operatorname{sgn}(B_s) \, dB_s$. @fig:ltim-levy compares the two pairs on one path.

::: figure fig:ltim-levy {fig=p6-ltim-levy width=0.95 panels=2}
(a) The pair $(\lvert B \rvert, L^0)$ on the path of @ex:ltim-one-path. (b) The pair $(S' - \beta, S')$, where $\beta = -\int \operatorname{sgn}(B) \, dB$ and $S'$ is its running maximum. The proof of @thm:ltim-levy shows that the two pairs are equal. On the grid they differ by at most $0.0085$.
:::

::: example ex:ltim-levy-probability (The local time exceeds $1$)
By @thm:ltim-levy and @cor:ctm-maximum, $\mathbb{P}(L^0_1 > 1) = \mathbb{P}(S_1 > 1) = \mathbb{P}(\lvert B_1 \rvert > 1) = 2 (1 - \Phi(1)) = 0.3173$. The package draws $20000$ paths with $1024$ steps on $[0, 1]$. The sums of @alg:ltim-tanaka exceed $1$ on a fraction $0.3145$ of them, and the maxima on the grid on a fraction $0.3090$, with the standard error $0.0033$. The first is within one standard error of $0.3173$. The second is low by $2.5$ standard errors: the maximum over the grid misses the peaks between the grid points.
:::

::: definition def:ltim-reflected (Reflected Brownian motion)
Let $x \ge 0$ and let $W$ be a Brownian motion from $0$. The process $Z = x + W + l$, where $(Z, l)$ is the pair of @lem:ltim-skorokhod for $y = x + W$, is the **reflected Brownian motion** from $x$.
:::

By the proof of @thm:ltim-levy, $\lvert B \rvert$ is a reflected Brownian motion from $0$, and $L^0$ is its pushing term. From $x > 0$, $\lvert x + B \rvert$ is a reflected Brownian motion from $x$ (@exr:ltim-reflected-start). The function `Reflected` of the package applies @alg:ltim-skorokhod to a Brownian path.

::: check chk:ltim-levy
1. Compute the pair of @lem:ltim-skorokhod for $y(t) = 1 - t$.
2. $L^0_1$ and $S_1$ have the same law. Are they equal almost surely?
:::
