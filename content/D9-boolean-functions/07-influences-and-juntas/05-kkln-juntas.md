---
title: Juntas
---

Friedgut's theorem in @sec:kkln-friedgut says that a function with a small total influence is near a function of few bits. This section makes the words "near" and "a function of few bits" exact. It also finds the best function of given bits and its distance from $f$.

::: definition def:kkln-junta (Junta) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$ and $J \subseteq [n]$.

1. The function $f$ *depends only on $J$* if $f(x) = f(y)$ for all $x$ and $y$ with $x_j = y_j$ for each $j \in J$.
2. For an integer $k \ge 0$, $f$ is a **junta** of $k$ bits, or a *$k$-junta*, if it depends only on some $J$ with $|J| \le k$.
3. For $\varepsilon \ge 0$, a Boolean $f$ is *$\varepsilon$-close to a $k$-junta* if $\operatorname{dist}(f, g) \le \varepsilon$ for a Boolean $k$-junta $g$, with the distance of @def:tlrn-distance.
:::

A $0$-junta is a constant, and a dictator $x_i$ is a $1$-junta. The function $\mathrm{Tribes}_{w, s}$ is a $ws$-junta and not less, since all its $ws$ influences are positive. A function that depends only on $J$ is a function of the values $x_j$ with $j \in J$. We often write it as a function on $\{-1, 1\}^J$.

Two tests tell whether $f$ depends only on $J$. First, this holds if and only if $\operatorname{Inf}_i[f] = 0$ for each $i \notin J$. One direction is the definition of influence. For the other, take $x$ and $y$ that agree on $J$. Change the coordinates outside $J$ from $x$ to $y$ one at a time. Each step flips one bit $i \notin J$, and $\operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2] = 0$ means that this flip never changes $f$. Second, the condition holds if and only if $\hat{f}(S) = 0$ for each $S \not\subseteq J$. One direction is the remark of @sec:tlrn-one-norm. The other holds since each $\chi_S$ with $S \subseteq J$ depends only on $J$. @exr:kkln-lean-junta asks for the first direction in Lean. So a $k$-junta has degree at most $k$.

## The best junta on given bits

Fix $J$. Among the Boolean functions that depend only on $J$, which one is nearest to $f$? Write $\bar{J} = [n] \setminus J$. By @prop:wcub-averaging, the mean over the coordinates in $\bar{J}$ is

$$ h = \mathbb{E}_{\bar{J}} f = \sum_{S \subseteq J} \hat{f}(S) \, \chi_S , $$ {#eq:kkln-mean}

and $h$ depends only on $J$. The value $h(x)$ is the mean of $f$ over the points that agree with $x$ on $J$. Let $W_{\not\subseteq J}[f] = \sum_{S \not\subseteq J} \hat{f}(S)^2$ be the weight outside $J$. For a real $t$ put $\operatorname{sgn} t = 1$ if $t \ge 0$ and $-1$ if $t < 0$.

::: proposition prop:kkln-best-junta (The best junta on given bits) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$, let $J \subseteq [n]$, let $h = \mathbb{E}_{\bar{J}} f$ and let $g = \operatorname{sgn} h$. Then $g$ is Boolean and depends only on $J$, and each Boolean $g'$ that depends only on $J$ has

$$ \operatorname{dist}(f, g') \ge \operatorname{dist}(f, g) = \tfrac{1}{2} - \tfrac{1}{2} \mathbb{E}|h| . $$

With $W = W_{\not\subseteq J}[f]$,

$$ \tfrac{1}{4} W \le \tfrac{1}{2} \big( 1 - \sqrt{1 - W} \big) \le \operatorname{dist}(f, g) \le \tfrac{1}{2} W . $$ {#eq:kkln-best-junta}
:::

::: proof
The function $g$ has the values $\pm 1$ and depends only on $J$, since $h$ does. Let $g'$ be Boolean and depend only on $J$. By @prop:wcub-distance, $\operatorname{dist}(f, g') = \frac{1}{2} - \frac{1}{2} \mathbb{E}[f g']$. Fix the coordinates in $J$, and take the mean over those in $\bar{J}$. The factor $g'$ is constant in this mean, and the mean of $f$ is $h$. So $\mathbb{E}[f g'] = \mathbb{E}[h g']$. Since $|g'| = 1$, $h g' \le |h|$ at each point, with equality where $g' = \operatorname{sgn} h$ or $h = 0$. So $\mathbb{E}[f g'] \le \mathbb{E}|h| = \mathbb{E}[h g]$, and the first claim follows.

By @eq:kkln-mean and Parseval's identity, $\mathbb{E}[h^2] = \sum_{S \subseteq J} \hat{f}(S)^2 = 1 - W$, since the weights of a Boolean function add up to $1$. The values of $h$ are means of values $\pm 1$, so $|h| \le 1$ and $h^2 \le |h|$. So $\mathbb{E}|h| \ge 1 - W$, and $\operatorname{dist}(f, g) \le \frac{1}{2} W$. By @thm:cauchy-schwarz-expectation, $\mathbb{E}|h| \le \sqrt{\mathbb{E}[h^2]} = \sqrt{1 - W}$, which gives the second inequality. The first one is $\sqrt{1 - W} \le 1 - \frac{1}{2} W$, which holds since $(1 - \frac{1}{2} W)^2 = 1 - W + \frac{1}{4} W^2$.
:::

A tie $h(x) = 0$ means that $f$ is $1$ on half of the points that agree with $x$ on $J$. Both values of $g$ are then wrong on half of these points, so any choice there is equally good. The rule $\operatorname{sgn} 0 = 1$ only makes $g$ unique.

The upper bound of @eq:kkln-best-junta is an equality when $h$ has the values $-1$, $0$ and $1$ only, since then $|h| = h^2$. The lower bound $\frac{1}{4} W$ shows that the weight outside $J$ is the right measure: $W_{\not\subseteq J}[f]$ lies between $2 \operatorname{dist}(f, g)$ and $4 \operatorname{dist}(f, g)$. The weight $W_{\not\subseteq J}[f] = \mathbb{E}[(f - h)^2]$ is a squared $L^2$ distance. For Boolean $f$ and $g$, $\mathbb{E}[(f - g)^2] = 4 \operatorname{dist}(f, g)$, since $(f - g)^2$ is $4$ where they differ and $0$ elsewhere.

## A worked example

Let $f$ on $\{-1, 1\}^4$ be $\mathrm{Maj}(x_2, x_3, x_4)$ if $x_1 = 1$, and $x_2$ if $x_1 = -1$. Here $x_1$ selects a majority or a dictator. This is not the selector of @ex:wcub-selector. With $\mathrm{Maj}(x_2, x_3, x_4) = \frac{1}{2}(x_2 + x_3 + x_4 - x_2 x_3 x_4)$,

$$ \begin{aligned} f &= \tfrac{1 + x_1}{2} \, \mathrm{Maj}(x_2, x_3, x_4) + \tfrac{1 - x_1}{2} \, x_2 \\ &= \tfrac{1}{4} \big( 3 x_2 + x_3 + x_4 - x_1 x_2 + x_1 x_3 + x_1 x_4 - x_2 x_3 x_4 - x_1 x_2 x_3 x_4 \big) . \end{aligned} $$

The influences are $\frac{1}{4}$, $\frac{3}{4}$, $\frac{1}{4}$ and $\frac{1}{4}$, and $\mathbf{I}[f] = \frac{3}{2}$. For instance, $x_1$ is a pivotal coordinate exactly when $\mathrm{Maj}(x_2, x_3, x_4) \ne x_2$, that is when $x_3 = x_4 = -x_2$.

Take $J = \{1, 2\}$. By @eq:kkln-mean, $h = \frac{3}{4} x_2 - \frac{1}{4} x_1 x_2$. So $h = \frac{1}{2} x_2$ if $x_1 = 1$, and $h = x_2$ if $x_1 = -1$. Then $g = x_2$, $\mathbb{E}|h| = \frac{3}{4}$ and $\operatorname{dist}(f, g) = \frac{1}{8}$. The weight outside $J$ is $W = 1 - \frac{9}{16} - \frac{1}{16} = \frac{3}{8}$. So @eq:kkln-best-junta reads $0.094 \le 0.105 \le \frac{1}{8} \le 0.1875$.

The best function of $\{1, 2\}$ does not use $x_1$, the bit that selects. The program `BestJunta` of the code finds the best function of each pair:

| $J$ | $\{1, 2\}$ | $\{2, 3\}$ | $\{2, 4\}$ | $\{1, 3\}$ | $\{1, 4\}$ | $\{3, 4\}$ |
| --- | --- | --- | --- | --- | --- | --- |
| best distance | $\frac{1}{8}$ | $\frac{1}{8}$ | $\frac{1}{8}$ | $\frac{3}{8}$ | $\frac{3}{8}$ | $\frac{3}{8}$ |

For $J = \{1\}$ we have $h = \hat{f}(\emptyset) = 0$, a tie at each point, and the distance is $\frac{1}{2}$ for both constants. The best $k$-junta has the distance $\frac{1}{8}$ for $k = 1, 2, 3$, by $g = x_2$, and $0$ for $k = 4$. So the extra bits help only when all of them are present. For $J = \{1, 2, 3\}$ the function $h$ has the values $-1$, $0$ and $1$, and $\operatorname{dist}(f, g) = \frac{1}{8} = \frac{1}{2} W$, so the upper bound of @eq:kkln-best-junta is an equality there.

```go file=examples/D9/kkl/kkl.go region=best-junta
sum := make(map[int]int64) // 2^(n - |J|) E[f | x_J] for each value x & j of the bits in J
for x, y := range v {
    sum[x&j] += y
}
g := make([]int64, len(v))
wrong := 0
for x, y := range v {
    g[x] = 1
    if sum[x&j] < 0 {
        g[x] = -1
    }
    if g[x] != y {
        wrong++
    }
}
return wrong, g
```

The program adds up $f$ over each class of points that agree on $J$, as $2^{n - |J|} h$, and takes the sign.

## Juntas and learning

A $k$-junta has degree at most $k$, so it is $0$-concentrated up to degree $k$ in the sense of @def:tlrn-concentration. The low-degree algorithm of @thm:tlrn-low-degree thus learns it, as @sec:tlrn-one-norm notes. A function that is $\varepsilon$-close to a $k$-junta $g$ has $\mathbb{E}[(f - g)^2] \le 4 \varepsilon$, so its weight above degree $k$ is at most $4 \varepsilon$. Indeed, the weight of $f - g$ above degree $k$ is that of $f$, and it is at most $\mathbb{E}[(f - g)^2]$. Friedgut's theorem gives such a $g$ for each $f$ with a small total influence.

::: check chk:kkln-juntas

1. Is $\mathrm{Maj}_3$ a $2$-junta? Find its best $1$-junta and the distance.
2. In @prop:kkln-best-junta, why is $\mathbb{E}[f g'] = \mathbb{E}[h g']$?
3. For $J = \emptyset$, what are $h$, $g$ and the distance? Compare with @eq:kkln-best-junta.
:::
