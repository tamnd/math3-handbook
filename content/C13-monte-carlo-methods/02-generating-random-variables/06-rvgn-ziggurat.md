---
title: Composition and the ziggurat
---

Rejection is fast when the envelope hugs the density. Marsaglia and Tsang build such an envelope for a decreasing density from many thin rectangles of equal area [@marsaglia2000]. The stack of rectangles looks like a stepped temple, a ziggurat. A round picks a rectangle, picks a point in it, and in most rounds accepts the point after one comparison. We first need a way to sample a mixture.

## Composition

::: proposition prop:rvgn-composition (Composition) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $g_1, \dots, g_K$ be densities on $\mathbb{R}^d$, and let $w_1, \dots, w_K \ge 0$ with $w_1 + \dots + w_K = 1$. Draw $I$ with $\mathbb{P}(I = i) = w_i$, and then $Y$ with the density $g_I$ given $I$. Then $Y$ has the density $g = \sum_i w_i g_i$. In particular, if $A_1, \dots, A_K$ are disjoint sets of finite positive volume and $w_i = \lambda(A_i) / \lambda(A)$ with $A = A_1 \cup \dots \cup A_K$, a uniform point of $A_I$ is a uniform point of $A$.
:::

::: proof
For a Borel set $B$, $\mathbb{P}(Y \in B) = \sum_i \mathbb{P}(I = i) \, \mathbb{P}(Y \in B \mid I = i) = \sum_i w_i \int_B g_i = \int_B g$. For the second claim, $\sum_i \frac{\lambda(A_i)}{\lambda(A)} \cdot \frac{\mathbf{1}_{A_i}}{\lambda(A_i)} = \frac{\mathbf{1}_A}{\lambda(A)}$. The claim stays true when the sets overlap in a set of volume zero.
:::

This is the **composition method**. It turns a hard density into a choice among easy ones.

## The ziggurat

Let $f : [0, \infty) \to (0, \infty)$ be continuous, strictly decreasing and integrable. Let $N \ge 2$, and let $0 = x_0 < x_1 < \dots < x_{N-1} = r$ and $v > 0$ satisfy

$$ x_i \big( f(x_{i-1}) - f(x_i) \big) = v \quad (1 \le i \le N - 1) , \qquad r f(r) + \int_r^\infty f(x) \, dx = v . $$ {#eq:rvgn-ziggurat-layers}

So the layer $L_i = [0, x_i] \times [f(x_i), f(x_{i-1})]$ for $i \ge 1$ has the area $v$. The base $L_0$ is the rectangle $[0, r] \times [0, f(r)]$ together with the tail $T = \{ (x, y) : x > r, \ 0 \le y \le f(x) \}$, also of area $v$. The **ziggurat method** runs rounds of four steps, with fresh uniforms $U$ and $U'$.

1. Draw $I$ uniform on $\{0, 1, \dots, N - 1\}$.
2. If $I \ge 1$, put $X = U x_I$. If $X < x_{I-1}$, return $X$. Otherwise put $Y = f(x_I) + U' (f(x_{I-1}) - f(x_I))$, and return $X$ if $Y < f(X)$.
3. If $I = 0$, put $X = U v / f(r)$. If $X < r$, return $X$. Otherwise return a sample of the density $f / \int_r^\infty f$ on $(r, \infty)$.
4. If nothing was returned, start a new round.

::: theorem thm:rvgn-ziggurat (The ziggurat is exact) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Under @eq:rvgn-ziggurat-layers the ziggurat method returns $X$ with the density $f / \int_0^\infty f$ on $[0, \infty)$. The number of rounds is geometric with the mean $M = N v / \int_0^\infty f$.
:::

The ziggurat is one rejection sampler. Its proposal is a mixture, and composition samples it. The test $X < x_{I-1}$ is a squeeze.

::: proof
Plan: a round draws a point $P$ uniform on the union $Z$ of the layers; it returns $X$ exactly when $P$ lies under the graph of $f$; this makes the round a round of a rejection sampler; @thm:rejection-correct then gives the law and the cost.

Step 1. Let a round draw $Y$ also when step 2 or 3 does not need it: uniform on $[0, f(r)]$ when $I = 0$ and $X < r$, and uniform on $[0, f(X)]$ in the tail. Put $P = (X, Y)$. Given $I = i \ge 1$, $P$ is uniform on $L_i$. Given $I = 0$, the event $X < r$ has the probability $r f(r) / v$, and then $P$ is uniform on the rectangle. The tail has the probability $\int_r^\infty f / v$, and there $P$ has the density $1 / \int_r^\infty f$ on $T$. By @prop:rvgn-composition, $P$ is uniform on $L_0$. The layers have equal areas and overlap only in segments, so by @prop:rvgn-composition again $P$ is uniform on $Z$, of area $N v$.

Step 2. Let $A_f = \{ (x, y) : x \ge 0, \ 0 \le y \le f(x) \}$. If $I \ge 1$ and $X < x_{I-1}$, then $Y \le f(x_{I-1}) < f(X)$. If $I = 0$ and $X < r$, then $Y \le f(r) < f(X)$. In the tail, $P \in A_f$. So in every case the round returns $X$ exactly when $P \in A_f$, up to the event $Y = f(X)$ of probability zero.

Step 3. For $x_{j-1} < x \le x_j$ the vertical section of $Z$ at $x$ is the interval $[0, f(x_{j-1})]$, and for $x > r$ it is $[0, f(x)]$. Call its length $H(x)$. Then $f \le H$. By the theorem of Tonelli, $X$ has the density $g = H / (N v)$, and given $X$, the height $Y$ is uniform on $[0, H(X)]$. So $V = Y / H(X)$ is uniform on $[0, 1]$ and independent of $X$. With $\bar f = f / \int f$ we get $\bar f \le M g$, and
$$ P \in A_f \iff V H(X) \le f(X) \iff V M g(X) \le \bar f(X) . $$
This is the test of @def:rejection-sampler for the proposal $g$. The rounds use fresh draws, so they are independent, and @thm:rejection-correct gives the density $\bar f$ and the geometric number of rounds with the mean $M$.
:::

For the normal law, $f(x) = e^{-x^2/2}$ gives the half-normal law, and a random sign gives $\mathcal{N}(0, 1)$. The tail needs an exact sampler. Marsaglia's method [@marsaglia2000] draws $t = E / r$ and accepts it when $2 E' \ge t^2$, for independent $E, E' \sim \operatorname{Exp}(1)$, and returns $r + t$. This is rejection from the density $r e^{-r t}$ for the density proportional to $e^{-(r + t)^2/2} = e^{-r^2/2} e^{-r t} e^{-t^2/2}$, with the test $e^{-E'} \le e^{-t^2/2}$.

To build the table, fix $r$, compute $v$ from the second equation of @eq:rvgn-ziggurat-layers, and solve the first equations downward for $x_{N-2}, \dots, x_1$. The value $f(x_1) + v / x_1$ must equal $f(0) = 1$. Our code finds $r$ by bisection on this condition.

::: example ex:rvgn-ziggurat-8 (Eight layers)
For $N = 8$ the program finds $r = 2.338371698247253$ and $v = 0.1761736401187775$, with these right ends.

| $i$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x_i$ | $0$ | $0.738369$ | $1.027386$ | $1.262970$ | $1.485359$ | $1.716508$ | $1.981905$ | $2.338372$ |
| $f(x_i)$ | $1$ | $0.761402$ | $0.589924$ | $0.450433$ | $0.331826$ | $0.229191$ | $0.140300$ | $0.064960$ |

Check the top layer by hand: $x_1 (1 - f(x_1)) = 0.738369 \cdot 0.238598 = 0.17617 = v$. The area under $f$ is $\int_0^\infty e^{-x^2/2} \, dx = 1.2533141373$, so $M = 8 v / 1.2533 = 1.1245$, and a round accepts with the probability $0.889261$. A round accepts at once, by the squeeze or in the rectangle of the base, with the probability $0.727954$.
:::

::: figure fig:rvgn-ziggurat {fig=c13-rvgn-ziggurat width=0.8}
The ziggurat with $N = 8$ layers for $f(x) = e^{-x^2/2}$. Each layer and the base have the area $v = 0.17617$. The light part of a layer lies left of $x_{i-1}$ and under the curve, so a point there is accepted at once. The base is the rectangle $[0, r] \times [0, f(r)]$ with the tail beyond $r = 2.3384$.
:::

Marsaglia and Tsang use $N = 128$ for the normal law. Our code gives $r = 3.442619855896652$ and $v = 0.009912563035336455$. Their paper prints $r = 3.442619855899$ and $v = 9.91256303526217 \cdot 10^{-3}$, which agree with ours to within $3 \cdot 10^{-12}$ and $10^{-13}$. The paper gives the efficiency $98.78\%$, and we find $1/M = 0.987789$. A round accepts at once with the probability $0.972440$. For $N = 256$ we find $r = 3.654152885361009$ against their $3.6541528853610088$, and $1/M = 0.993322$ against their $99.33\%$. The test file checks these values.

```go file=examples/C13/rng/ziggurat.go region=sample
// HalfNormal samples the density proportional to exp(-x^2/2) on [0, inf).
func (z *Ziggurat) HalfNormal(s Source) float64 {
    for {
        i := int(Below(s, uint64(z.N)))
        if i == 0 { // the base: a rectangle and the tail, area v
            x := z.V * Uniform(s) / z.F[z.N-1]
            if x < z.R {
                return x
            }
            return z.R + NormalTail(s, z.R)
        }
        x := Uniform(s) * z.X[i]
        if x < z.X[i-1] { // under the curve for sure
            return x
        }
        y := z.F[i] + Uniform(s)*(z.F[i-1]-z.F[i])
        if y < gauss(x) {
            return x
        }
    }
}
```

::: check chk:rvgn-ziggurat

1. What is the probability that a round of the ziggurat with $N = 8$ needs the exponential?
2. Why must $f$ be decreasing for the squeeze $X < x_{I-1}$?
3. Find the tail sampler for $f(x) = e^{-x}$.
:::
